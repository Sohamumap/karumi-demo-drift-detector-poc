import json
from drift import check, health

S = json.load(open("data/demo_script.json")); U = json.load(open("data/ui_after_release.json"))
R = {r["step"]: r for r in check(S, U)}

def test_case_change_is_ok():
    assert R[2]["status"] == "ok"

def test_renamed_suggests_new_label():
    assert R[4]["status"] == "renamed" and R[4]["suggest"] == "Export to CSV"

def test_moved_to_other_screen():
    assert R[6]["status"] == "moved" and R[6]["suggest"] == "Settings"

def test_missing_and_unsupported_claim_block_demo():
    assert R[5]["status"] == "missing"
    assert R[8]["status"] == "claim_unsupported" and R[8]["missing"] == ["AI Forecast"]
    assert health(list(R.values()))["safe_to_demo"] is False

def test_claim_about_renamed_feature_still_supported():
    assert R[3]["status"] == "ok"
