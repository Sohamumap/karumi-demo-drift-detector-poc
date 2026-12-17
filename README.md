# Demo drift detector for live product demo agents

**An independent proof of concept for Karumi, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Karumi. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Karumi is an AI agent that gives personalised live product demos to prospects around the clock.

## The problem I think you face

A demo agent that runs 24 hours a day is only as good as the product map it was given. After each release buttons get renamed, pages move and features change plans, and the agent finds out in front of a prospect: it clicks something that isn't there, or promises a feature the UI no longer shows. Someone needs to know which demo steps broke before the next call, not after.

## What this proof of concept does

- Compares every scripted step with a snapshot of the UI after the release.
- Tells a renamed element from a moved one and suggests the fix for each.
- Checks spoken claims against features that actually exist in the UI.
- Says whether the demo is safe to run, and which steps block it.

## How it works

```mermaid
flowchart TD
    R[New release] --> U[Snapshot UI: screens and visible elements]
    D[Demo script steps] --> C{Step type}
    U --> C
    C -->|click| E{Label on that screen?}
    E -->|yes| OK[ok]
    E -->|close match| RN[renamed: suggest new label]
    E -->|on another screen| MV[moved: suggest screen]
    E -->|nowhere| MS[missing: blocks demo]
    C -->|say| F{Every claimed feature in UI?}
    F -->|yes| OK
    F -->|no| CU[unsupported claim: blocks demo]
    RN --> H[Demo health report]
    MV --> H
    MS --> H
    CU --> H
    OK --> H
```

## Architecture

```mermaid
flowchart LR
    CI[Customer release / CI] --> SNAP[UI crawler snapshot]
    SNAP --> DR[drift.check]
    SCRIPT[(Demo scripts per persona)] --> DR
    DR --> FIX[Auto-apply renames / moves]
    DR --> ALERT[Alert: blocking steps]
    FIX --> AGENT[Live demo agent]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (5 passed)
```

## Demo output

```text
step 1: ok                Reports
step 2: ok                Revenue Overview
step 3: ok                You can export any chart to CSV or schedule it by email.
step 4: renamed           Export CSV -> Export to CSV
step 5: missing           Share link
step 6: moved             Integrations -> Settings
step 7: ok                Connect Salesforce
step 8: claim_unsupported And our AI forecast predicts next quarter. (no UI for: AI Forecast)

4 of 8 steps need a change, 2 block the demo. Safe to demo: False
```

## What's in the repo

| File | What it does |
|---|---|
| `drift.py` | Step classification and demo health |
| `data/demo_script.json` | An eight-step mock demo script |
| `data/ui_after_release.json` | Mock UI after a release, with a rename, a move and a removal |
| `demo.py` | Checks the script and prints what needs fixing |
| `tests/` | Tests for each kind of drift |

## What I inferred, and the limits

I inferred this from Karumi's public description of an agent that gives live product demos. I don't know how your agent maps a product; the UI snapshot here is a simple list of labels per screen, where a real one would come from a crawl of the customer's app.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
