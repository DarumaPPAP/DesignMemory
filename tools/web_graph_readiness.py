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


def wait_exploration_ready(page, expected, final_url, normalize, *, notices, timeout=8):
    """Keep content, notice, URL and viewport gates; observe document motion.

    Graph semantic stability and local Playwright actionability are independent.
    """
    started = time.monotonic()
    deadline = started + timeout
    samples = []
    consecutive = 0
    notice_settle_used = False
    reason = "no readiness samples"
    while (sample_time := time.monotonic()) < deadline:
        if normalize(page.url) != final_url:
            raise ValueError("page URL changed during exploration")
        probe_started=time.perf_counter()
        state = probe(page)
        probe_ms=round((time.perf_counter()-probe_started)*1000,1)
        blocker = known_blocker(state)
        issue = geometry_issue(state, expected)
        content = content_issue(page, state)
        reason = "; ".join(x for x in (blocker, issue, content) if x)
        samples.append({"geometry": dict(state["geometry"]), "eligible": not reason,
                        "elapsed_ms":round((sample_time-started)*1000),
                        "probe_ms":probe_ms,
                        "browser_probe_ms":state.get("browser_probe_ms"),
                        "blocked_by_notice":bool(blocker),"geometry_issue":bool(issue),
                        "content_unready":bool(content),
                        "content_signals":{key:state.get(key) for key in
                                           ("ready","fonts","hasBody","loader","pendingImages")}})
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
