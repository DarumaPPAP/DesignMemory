"""In-memory viewport samples for exploratory pixel-change evidence."""
import io
import time

from PIL import Image, ImageChops


def sample(page):
    started=time.monotonic()
    raw=page.screenshot(type="png",timeout=3500)
    with Image.open(io.BytesIO(raw)) as image:
        reduced=image.convert("RGB").resize((96,64),Image.Resampling.BOX)
    return reduced,round((time.monotonic()-started)*1000,1)


def compare(idle_before,idle_after,after_input,threshold=18):
    """Compare the same viewport in three samples; no claim of causality."""
    a,b,c=idle_before[0],idle_after[0],after_input[0]
    idle=ImageChops.difference(a,b).tobytes()
    after=ImageChops.difference(b,c).tobytes()
    counts={"idle":0,"post_input":0,"overlap":0,"outside_idle":0}
    for index in range(0,len(idle),3):
        i=max(idle[index:index+3])>=threshold
        p=max(after[index:index+3])>=threshold
        counts["idle"]+=i
        counts["post_input"]+=p
        counts["overlap"]+=i and p
        counts["outside_idle"]+=p and not i
    return {"pixel_counts":counts,"sample_size":list(a.size),"channel_threshold":threshold,
            "sample_ms":[s[1] for s in (idle_before,idle_after,after_input)],
            "classification":"sampled_difference_only","source_images_saved":False}
