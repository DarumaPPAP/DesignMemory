"""Exploration-only readiness; never formal capture approval."""
import time
from playwright.sync_api import TimeoutError as BrowserTimeout
from capture_quality import (PROBE, known_blocker, geometry_issue, content_issue,
                             SAMPLE_MS, STABLE_SAMPLES)


class ExplorationReadinessTimeout(ValueError):
    def __init__(self,reason,samples):
        super().__init__("exploration readiness timeout: "+reason)
        self.readiness_samples=samples


def probe(page):
    return page.evaluate("() => {const start=performance.now();const state=("+PROBE+
                         ")(false);return {...state,browser_probe_ms:performance.now()-start};}")


def quality(page,state,expected):
    blocker=known_blocker(state)
    issue=geometry_issue(state,expected)
    content=content_issue(page,state)
    return blocker,issue,content


def sample_record(state, failures):
    blocker,issue,content=failures
    return {"geometry":dict(state["geometry"]),"eligible":not any(failures),
            "blocked_by_notice":bool(blocker),"geometry_issue":bool(issue),
            "content_unready":bool(content),
            "browser_probe_ms":state.get("browser_probe_ms"),
            "content_signals":{key:state.get(key) for key in
                               ("ready","fonts","hasBody","loader","pendingImages")}}


def browser_batch(page):
    # Multiple samples in a single protocol round trip. This is a read-only
    # observation and preserves the same minimum interval and sample count.
    return page.evaluate("""async ([count,interval]) => {
      const probe=("""+PROBE+"""), start=performance.now(), url=location.href, results=[];
      for(let i=0;i<count;i++){
        if(i)await new Promise(resolve=>setTimeout(resolve,interval));
        const probeStart=performance.now(), state=probe(false);
        results.push({...state,browser_probe_ms:performance.now()-probeStart,
          browser_batch_elapsed_ms:probeStart-start,same_url:location.href===url});
      }
      return results;
    }""",[STABLE_SAMPLES,SAMPLE_MS])


def wait_exploration_ready(page, expected, final_url, normalize, *, notices, timeout=8,batch=False):
    """Keep content, notice, URL and viewport gates; observe document motion.

    Graph semantic stability and local Playwright actionability are independent.
    """
    started = time.monotonic()
    deadline = started + timeout
    samples = []
    consecutive = 0
    notice_settle_used = False
    reason = "no readiness samples"
    if batch:
        if normalize(page.url)!=final_url:
            raise ValueError("page URL changed before batched exploration")
        observations=browser_batch(page)
        elapsed=time.monotonic()-started
        for state in observations:
            item=sample_record(state,quality(page,state,expected))
            item.update({"browser_batch_elapsed_ms":state["browser_batch_elapsed_ms"],
                         "batch_return_ms":round(elapsed*1000),
                         "same_url":state["same_url"]})
            samples.append(item)
        if normalize(page.url)!=final_url or not all(x["same_url"] for x in samples):
            raise ValueError("page URL changed during batched exploration")
        if (elapsed<=timeout and len(samples)==STABLE_SAMPLES and all(x["eligible"] for x in samples)
                and all(b["browser_batch_elapsed_ms"]-a["browser_batch_elapsed_ms"]>=SAMPLE_MS
                        for a,b in zip(samples,samples[1:]))):
            return {"samples":samples,"geometry_stable":all(s["geometry"]==samples[0]["geometry"] for s in samples),
                    "capture_approved":False,"batch_used":True}
        reason="three eligible browser samples were not returned within the observation contract"
    while (sample_time := time.monotonic()) < deadline:
        if normalize(page.url) != final_url:
            raise ValueError("page URL changed during exploration")
        probe_started=time.perf_counter()
        state = probe(page)
        probe_ms=round((time.perf_counter()-probe_started)*1000,1)
        blocker,issue,content=quality(page,state,expected)
        reason = "; ".join(x for x in (blocker, issue, content) if x)
        item=sample_record(state,(blocker,issue,content))
        item.update({"elapsed_ms":round((sample_time-started)*1000),"probe_ms":probe_ms})
        samples.append(item)
        if blocker and state["ready"] and notices.resolve(page, state):
            consecutive = 0
            samples[-1]["notice_resolved"] = True
            # A successful scoped action starts a new observation epoch.
            # Leave room for consecutive samples when it completes late.
            if not notice_settle_used:
                notice_settle_used = True
                deadline=max(deadline,time.monotonic()+STABLE_SAMPLES*SAMPLE_MS/1000)
            continue
        consecutive = 0 if reason else consecutive + 1
        if consecutive >= STABLE_SAMPLES:
            recent = samples[-STABLE_SAMPLES:]
            return {"samples": samples, "geometry_stable": all(
                s["geometry"] == recent[0]["geometry"] for s in recent),
                "capture_approved": False}
        if state.get("fonts") is False and not blocker and not issue:
            # Once fonts become ready, start the eligible sequence promptly.
            # Eligible samples still wait the existing full interval.
            remaining=int((deadline-time.monotonic())*1000)
            if remaining>0:
                try:
                    page.wait_for_function("() => document.fonts.status==='loaded'",
                                           polling=50,timeout=min(SAMPLE_MS,remaining))
                except BrowserTimeout:
                    pass
            continue
        page.wait_for_timeout(SAMPLE_MS)
    raise ExplorationReadinessTimeout(reason or "insufficient consecutive eligible samples",samples)
