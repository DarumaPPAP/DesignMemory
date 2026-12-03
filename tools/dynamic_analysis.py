"""Local, bounded recording inspection and timestamp-grounded analysis (v4).
Media is copied unchanged; sampled PNGs are generated from decoded video frames.
No browser capture, audio transcription, semantic inference, or remote media fetching.
"""
import argparse
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urlsplit

from PIL import Image, ImageChops

MAX_BYTES = 20 * 1024 * 1024
MAX_MS = 30_000
MAX_PIXELS = 1920 * 1080
MAX_FRAMES = 1800
MAX_SAMPLES = 12
GENRES = ("layout", "ui", "effect", "visual-design")
DIGEST = re.compile(r"[0-9a-f]{64}")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MEDIA_PATH = re.compile(r"assets/analysis-r([0-9]{2,})-recording\.(mp4|webm)")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and 0 < len(value.strip()) <= 3000


def fields(obj, keys):
    return isinstance(obj, dict) and set(obj) == set(keys)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def command(argv):
    try:
        result = subprocess.run(argv, capture_output=True, check=True, timeout=60)
    except FileNotFoundError as e:
        raise ValueError("FFmpeg and ffprobe must be installed") from e
    except subprocess.CalledProcessError as e:
        raise ValueError("media command failed: " + e.stderr.decode("utf-8", "replace")[-1000:]) from e
    except subprocess.TimeoutExpired as e:
        raise ValueError("media command timed out") from e
    return result.stdout


def millis(value):
    d = Decimal(str(value))
    require(d.is_finite(), "invalid media timestamp")
    return int((d * 1000).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def input_args(clip):
    require(clip.is_file() and not clip.is_symlink() and 0 < clip.stat().st_size <= MAX_BYTES,
            "recording must be a local regular file <=20 MiB")
    require(clip.suffix.lower() in (".mp4", ".webm"), "recording must be MP4 or WebM")
    fmt = "mov" if clip.suffix.lower() == ".mp4" else "matroska"
    return ["-protocol_whitelist", "file,pipe", "-f", fmt]


def inspect(clip):
    args = input_args(clip)
    clip = clip.resolve()
    header = json.loads(command(["ffprobe", "-v", "error", *args,
                                "-show_streams", "-show_format", "-of", "json", str(clip)]))
    streams = header["streams"]
    videos = [s for s in streams if s["codec_type"] == "video"]
    audios = [s for s in streams if s["codec_type"] == "audio"]
    require(len(videos) == 1 and len(audios) <= 1 and len(streams) == 1 + len(audios),
            "one video and at most one audio stream required")
    video = videos[0]
    require(not video.get("disposition", {}).get("attached_pic"), "attached image is not a recording")
    require(not any(d.get("rotation",0) for d in video.get("side_data_list",[])), "rotated recording not supported")
    w, h = video["width"], video["height"]
    require(type(w) is int and type(h) is int and 0 < w <= 1920 and 0 < h <= 1920
            and w * h <= MAX_PIXELS, "recording dimensions exceed budget")
    duration = millis(header["format"]["duration"])
    require(0 < duration <= MAX_MS, "recording duration must be <=30 seconds")
    frames = json.loads(command(["ffprobe", "-v", "error", *args, "-select_streams", "v:0",
                                "-show_frames", "-show_entries",
                                "frame=best_effort_timestamp_time,width,height",
                                "-of", "json", str(clip)]))["frames"]
    require(2 <= len(frames) <= MAX_FRAMES, "recording frame count exceeds budget or is too short")
    require(all(f["width"] == w and f["height"] == h for f in frames), "variable frame dimensions")
    pts = [Decimal(f["best_effort_timestamp_time"]) for f in frames]
    times = [millis(p - pts[0]) for p in pts]
    require(times[0] == 0 and all(a < b for a,b in zip(times,times[1:]))
            and times[-1] <= duration, "nonmonotonic/out-of-range frame timestamps")
    return {"width":w, "height":h, "duration_ms":duration, "audio":bool(audios),
            "frame_count":len(times), "first_video_pts_ms":millis(pts[0]), "times_ms":times}


def sample_frames(clip, frames, info):
    require(isinstance(frames,list) and 2 <= len(frames) <= MAX_SAMPLES
            and all(type(n) is int and 0 <= n < info["frame_count"] for n in frames)
            and frames == sorted(set(frames)), "sample frames must be 2–12 unique ascending indices")
    args = input_args(clip)
    clip = clip.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp)
        filt = "select=" + "+".join("eq(n\\," + str(n) + ")" for n in frames)
        command(["ffmpeg", "-v", "error", "-nostdin", *args, "-noautorotate", "-i", str(clip),
                 "-map", "0:v:0", "-an", "-vf", filt, "-fps_mode", "passthrough",
                 "-frames:v", str(len(frames)), "-c:v", "png", "-threads", "1",
                 "-start_number", "0", str(target/"frame-%03d.png")])
        paths = sorted(target.glob("frame-*.png"))
        require(len(paths) == len(frames), "frame extraction count mismatch")
        result = {}
        for n,p in zip(frames,paths):
            raw = p.read_bytes()
            require(len(raw) <= MAX_BYTES, "sample image exceeds budget")
            with Image.open(io.BytesIO(raw)) as image:
                require(image.format == "PNG" and image.size == (info["width"],info["height"]),
                        "extracted frame dimensions mismatch")
                image.load()
            result[n] = raw
        return result


def validate_manifest(resource, m, info):
    require(fields(m, ("analysis_version","resource_id","source_commit","analyst","model",
                       "capture","samples","actions","elements","limitations"))
            and m["analysis_version"] == 4 and m["resource_id"] == resource["id"],
            "invalid dynamic manifest/resource")
    require(isinstance(m["source_commit"],str) and re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})",m["source_commit"])
            and text(m["analyst"]) and (m["model"] is None or text(m["model"])), "invalid provenance")
    c = m["capture"]
    require(fields(c, ("sha256","url","end_url","captured_at","device","method","review","playback_reviewed","audio_reviewed"))
            and isinstance(c["sha256"],str) and DIGEST.fullmatch(c["sha256"])
            and c["url"] == resource["source_url"]
            and c["device"] == {"pc":"desktop","mobile":"mobile"}.get(resource.get("device"))
            and text(c["method"])
            and type(c["playback_reviewed"]) is bool and type(c["audio_reviewed"]) is bool, "invalid capture provenance")
    if c["end_url"] is not None:
        require(isinstance(c["end_url"],str) and not re.search(r"[\s\\\x00-\x1f]",c["end_url"]), "invalid end URL")
        start,end=urlsplit(c["url"]),urlsplit(c["end_url"])
        require((start.scheme,start.netloc)==(end.scheme,end.netloc) and not end.username and not end.password,
                "recorded navigation must remain on the registered origin")
    require(isinstance(c["captured_at"],str) and datetime.fromisoformat(c["captured_at"].replace("Z","+00:00")).utcoffset() is not None,
            "capture timestamp must include timezone")
    review = c["review"]
    require(fields(review,("state","cookie","overlay","note")) and review["state"]=="normal"
            and review["cookie"] in ("absent","rejected","necessary-only","closed","accepted")
            and review["overlay"] in ("absent","dismissed") and text(review["note"]),
            "normal recording review required")
    require(not c["audio_reviewed"] or info["audio"], "audio reviewed but recording has no audio")
    samples=m["samples"]
    require(isinstance(samples,list) and 2<=len(samples)<=MAX_SAMPLES
            and all(type(n) is int and 0<=n<info["frame_count"] for n in samples)
            and samples==sorted(set(samples)), "invalid sample indices")
    require(isinstance(m["limitations"],list) and m["limitations"] and all(text(s) for s in m["limitations"]),
            "recording limitations required")
    actions=m["actions"]
    require(isinstance(actions,list) and len(actions)<=40, "invalid action log")
    by_id={}
    prev=-1
    for a in actions:
        require(fields(a,("id","ms","action","target","basis")) and isinstance(a["id"],str)
                and SLUG.fullmatch(a["id"]) and a["id"] not in by_id
                and type(a["ms"]) is int and prev<=a["ms"]<=info["duration_ms"]
                and a["ms"]>=0 and text(a["action"]) and text(a["target"])
                and a["basis"] in ("visible","recorded-log"), "invalid action/time/basis")
        by_id[a["id"]]=a
        prev=a["ms"]
    elements=m["elements"]
    require(isinstance(elements,list) and 1<=len(elements)<=12, "1–12 temporal elements required")
    used=set()
    referenced=set()
    for e in elements:
        require(fields(e,("id","name","genre","trigger","states","audio_observation",
                          "interpretation","application","constraints"))
                and isinstance(e["id"],str) and SLUG.fullmatch(e["id"]) and e["id"] not in used
                and e["genre"] in GENRES and all(text(e[k]) for k in
                    ("name","interpretation","application","constraints")), "invalid temporal element")
        used.add(e["id"])
        states=e["states"]
        require(isinstance(states,list) and 2<=len(states)<=MAX_SAMPLES, "at least two observed states required")
        indices=[]
        for s in states:
            require(fields(s,("frame","observation")) and type(s["frame"]) is int and s["frame"] in samples
                    and text(s["observation"]), "state must reference an observed sample")
            indices.append(s["frame"])
        require(indices==sorted(set(indices)), "temporal states must be strictly ordered")
        referenced.update(indices)
        require(e["trigger"] is None or (isinstance(e["trigger"],str) and e["trigger"] in by_id
                and by_id[e["trigger"]]["ms"]<=info["times_ms"][indices[-1]]), "invalid action reference")
        audio=e["audio_observation"]
        require(audio is None or (e["genre"] in ("ui","effect") and info["audio"] and c["audio_reviewed"]
                                and fields(audio,("start_ms","end_ms","statement"))
                                and type(audio["start_ms"]) is int and type(audio["end_ms"]) is int
                                and 0<=audio["start_ms"]<audio["end_ms"]<=info["duration_ms"]
                                and text(audio["statement"])), "audio observation requires listened audio and a valid interval")
    require(referenced == set(samples), "unused frame samples")


def make_run(resource, m, clip, number, old_runs):
    info=inspect(clip)
    raw=clip.read_bytes()
    validate_manifest(resource,m,info)
    require(sha(raw)==m["capture"]["sha256"], "recording hash mismatch")
    existing=next((r["media"] for r in old_runs if r.get("analysis_version")==4
                   and r["media"]["sha256"]==m["capture"]["sha256"]),None)
    path=existing["path"] if existing else f"assets/analysis-r{number:02d}-recording{clip.suffix.lower()}"
    media={"path":path,"sha256":sha(raw),**{k:v for k,v in info.items() if k!="times_ms"}}
    if existing:
        require(existing==media, "reused recording metadata mismatch")
    pictures={} if existing else {path:raw}
    derived=[]
    for n,data in sample_frames(clip,m["samples"],info).items():
        name=f"assets/analysis-r{number:02d}-frame-{n:04d}.png"
        derived.append({"kind":"frame","path":name,"sha256":sha(data),"source_path":path,
                        "source_sha256":media["sha256"],"frame":n,"ms":info["times_ms"][n]})
        pictures[name]=data
    return media,derived,pictures


def verify(folder,resource,run,number,decode=False):
    media=run.get("media")
    require(fields(media,("path","sha256","width","height","duration_ms","audio","frame_count","first_video_pts_ms"))
            and isinstance(media["path"],str) and MEDIA_PATH.fullmatch(media["path"])
            and int(MEDIA_PATH.fullmatch(media["path"])[1])<=number
            and isinstance(media["sha256"],str) and DIGEST.fullmatch(media["sha256"]), "invalid recording metadata")
    clip=folder/media["path"]
    input_args(clip)
    require(sha(clip.read_bytes())==media["sha256"],"recording hash mismatch")
    m=run["temporal_manifest"]
    require(m["capture"]["sha256"]==media["sha256"],"recording manifest hash mismatch")
    derived=run.get("derived")
    require(isinstance(derived,list) and 2<=len(derived)<=MAX_SAMPLES, "invalid frame list")
    require(type(media["frame_count"]) is int and 2<=media["frame_count"]<=MAX_FRAMES
            and type(media["duration_ms"]) is int and 0<media["duration_ms"]<=MAX_MS
            and type(media["width"]) is int and type(media["height"]) is int
            and 0<media["width"]<=1920 and 0<media["height"]<=1920
            and media["width"]*media["height"]<=MAX_PIXELS and type(media["audio"]) is bool
            and type(media["first_video_pts_ms"]) is int,"invalid recording geometry/time")
    times=[None]*media["frame_count"]
    paths={media["path"]}
    previous=-1
    for d in derived:
        require(fields(d,("kind","path","sha256","source_path","source_sha256","frame","ms"))
                and d["kind"]=="frame" and type(d["frame"]) is int and 0<=d["frame"]<len(times)
                and type(d["ms"]) is int and previous<d["ms"]<=media["duration_ms"]
                and d["path"]==f"assets/analysis-r{number:02d}-frame-{d['frame']:04d}.png"
                and d["source_path"]==media["path"] and d["source_sha256"]==media["sha256"]
                and d["path"] not in paths and isinstance(d["sha256"],str) and DIGEST.fullmatch(d["sha256"]),
                "invalid dynamic frame provenance")
        path=folder/d["path"]
        require(path.is_file() and not path.is_symlink() and 0<path.stat().st_size<=MAX_BYTES
                and sha(path.read_bytes())==d["sha256"],"dynamic frame hash mismatch")
        with Image.open(path) as image:
            require(image.format=="PNG" and image.size==(media["width"],media["height"]),
                    "dynamic frame size mismatch")
            image.load()
        paths.add(d["path"])
        times[d["frame"]]=d["ms"]
        previous=d["ms"]
    require([d["frame"] for d in derived]==m["samples"],"dynamic frame selection mismatch")
    validate_manifest(resource,m,{**media,"times_ms":times})
    if decode:
        info=inspect(clip)
        require({k:v for k,v in info.items() if k!="times_ms"}=={k:v for k,v in media.items() if k not in ("path","sha256")},
                "recording probe mismatch")
        require(all(info["times_ms"][d["frame"]]==d["ms"] for d in derived),"recording timestamp mismatch")
        samples=sample_frames(clip,m["samples"],info)
        for d in derived:
            with Image.open(folder/d["path"]) as a, Image.open(io.BytesIO(samples[d["frame"]])) as b:
                require(ImageChops.difference(a.convert("RGB"),b.convert("RGB")).getbbox() is None,
                        "dynamic frame pixels differ from decoded source")
    return paths


def render_run(run):
    # Import locally to avoid circular dependency with markdown_format.
    from markdown_format import visible
    m=run["temporal_manifest"]
    media=run["media"]
    by_frame={d["frame"]:d for d in run["derived"]}
    actions={a["id"]:a for a in m["actions"]}
    result={g:[] for g in GENRES}
    for e in m["elements"]:
        lines=["### "+visible(e["name"]),"",f"[元動画]({media['path']}) · {m['capture']['device']} · {media['duration_ms']} ms",
               "",("連続再生確認済み。" if m["capture"]["playback_reviewed"] else "サンプルフレームのみ確認。連続挙動は未観測。"),""]
        if m["capture"]["end_url"] is not None:
            lines += ["遷移元URL："+visible(m["capture"]["url"]),"",
                      "録画終了時URL："+visible(m["capture"]["end_url"]),""]
        lines += ["**操作・開始条件（記録）**",""]
        if e["trigger"] is None:
            lines+=["未記録。因果関係は断定しない。",""]
        else:
            a=actions[e["trigger"]]
            lines += [f"{a['ms']} ms · {visible(a['action'])} / {visible(a['target'])} · {a['basis']}",""]
        start=by_frame[e["states"][0]["frame"]]["ms"]
        end=by_frame[e["states"][-1]["frame"]]["ms"]
        lines+=["**時系列観測（動画先頭フレーム基準）**","",
                f"観測区間：{start}–{end} ms（差 {end-start} ms。実装Durationではない）",""]
        for state in e["states"]:
            d=by_frame[state["frame"]]
            lines += [f"#### {d['ms']} ms / frame {d['frame']}","",
                      f"![{visible(e['name'])} {d['ms']} ms]({d['path']})","",visible(state["observation"]),""]
        if e["audio_observation"] is not None:
            audio=e["audio_observation"]
            lines += ["**音声の観測（試聴記録）**","",
                      f"{audio['start_ms']}–{audio['end_ms']} ms（試聴区間・厳密な同期計測ではない）",
                      "",visible(audio["statement"]),""]
        lines += ["**ニュアンス・解釈（仮説）**","",visible(e["interpretation"]),"",
                  "**応用方法**","",visible(e["application"]),"",
                  "**適用上の注意**","",visible(e["constraints"]),"",
                  "**未観測・限界**",""]+["- "+visible(x) for x in m["limitations"]]
        result[e["genre"]].append("\n".join(lines))
    return result


def main():
    parser=argparse.ArgumentParser(description="Inspect a reviewed local MP4/WebM and extract exact indexed frames.")
    parser.add_argument("--clip",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--frames",help="comma-separated decoded frame indices (default: 6 evenly spaced)")
    a=parser.parse_args()
    info=inspect(a.clip)
    indices=[int(x) for x in a.frames.split(",")] if a.frames else sorted(set(
        round(i*(info["frame_count"]-1)/5) for i in range(6)))
    data=sample_frames(a.clip,indices,info)
    require(not a.output.exists(),"output must not already exist")
    a.output.mkdir(parents=True)
    rows=[]
    for n,raw in data.items():
        name=f"frame-{n:04d}.png"
        (a.output/name).write_bytes(raw)
        rows.append({"frame":n,"ms":info["times_ms"][n],"path":name,"sha256":sha(raw)})
    print(json.dumps({"sha256":sha(a.clip.read_bytes()),**{k:v for k,v in info.items() if k!="times_ms"},
                      "samples":rows},ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
