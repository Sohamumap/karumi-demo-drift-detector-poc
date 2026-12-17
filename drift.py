"""Check a demo script against the product as it is after a release.

A live demo agent follows scripted steps: 'click Reports', 'open the Revenue chart', 'say: you can
export to CSV'. After a release a button gets renamed, a page moves, a feature goes behind a plan.
This compares each step's target with a snapshot of the UI (a list of screens, each with its
visible elements) and classifies every step:
- ok: the element is there on that screen;
- renamed: no exact match, but a close label exists on the same screen (suggest the fix);
- moved: the exact label is on a different screen (suggest the new screen);
- missing: nowhere to be found (the step must be rewritten before the next demo);
- claim_unsupported: a spoken claim mentions a feature with no element anywhere in the UI."""
import difflib


def norm(s):
    return " ".join(s.lower().replace("&", "and").split())


def index(ui):
    where = {}
    for screen, els in ui.items():
        for e in els:
            where.setdefault(norm(e), []).append(screen)
    return where


def check_step(step, ui, where):
    if step["action"] == "say":
        missing = [f for f in step.get("features", [])
                   if norm(f) not in where and not difflib.get_close_matches(norm(f), list(where), n=1, cutoff=0.75)]
        return {"status": "claim_unsupported", "missing": missing} if missing else {"status": "ok"}
    target, screen = norm(step["target"]), step["screen"]
    on_screen = [norm(e) for e in ui.get(screen, [])]
    if target in on_screen:
        return {"status": "ok"}
    close = difflib.get_close_matches(target, on_screen, n=1, cutoff=0.6)
    if close:
        return {"status": "renamed", "suggest": next(e for e in ui[screen] if norm(e) == close[0])}
    if target in where:
        return {"status": "moved", "suggest": where[target][0]}
    return {"status": "missing"}


def check(script, ui):
    where = index(ui)
    return [dict(step=i + 1, **s, **check_step(s, ui, where)) for i, s in enumerate(script)]


def health(results):
    bad = [r for r in results if r["status"] != "ok"]
    blocking = [r for r in bad if r["status"] in ("missing", "claim_unsupported")]
    return {"steps": len(results), "needs_change": len(bad), "blocking": len(blocking),
            "safe_to_demo": not blocking}
