"""Exploration-only readiness; never formal capture approval."""
import time
from capture_quality import (probe, known_blocker, geometry_issue, content_issue,
                             SAMPLE_MS, STABLE_SAMPLES)


def wait_exploration_ready(page, expected, final_url, normalize, *, notices, timeout=8):
    """Keep content, notice, URL and viewport gates; observe document motion.

    Graph semantic stability and local Playwright actionability are independent.
    """
    deadline = time.monotonic() + timeout
    samples = []
    consecutive = 0
    reason = "no readiness samples"
    while time.monotonic() < deadline:
        if normalize(page.url) != final_url:
            raise ValueError("page URL changed during exploration")
        state = probe(page)
        blocker = known_blocker(state)
        if blocker and state["ready"] and notices.resolve(page, state):
            consecutive = 0
            page.wait_for_timeout(SAMPLE_MS)
            continue
        issue = geometry_issue(state, expected)
        content = content_issue(page, state)
        reason = "; ".join(x for x in (blocker, issue, content) if x)
        samples.append({"geometry": dict(state["geometry"]), "eligible": not reason})
        consecutive = 0 if reason else consecutive + 1
        if consecutive >= STABLE_SAMPLES:
            recent = samples[-STABLE_SAMPLES:]
            return {"samples": samples, "geometry_stable": all(
                s["geometry"] == recent[0]["geometry"] for s in recent),
                "capture_approved": False}
        page.wait_for_timeout(SAMPLE_MS)
    raise ValueError("exploration readiness timeout: " + (reason or "insufficient consecutive eligible samples"))
