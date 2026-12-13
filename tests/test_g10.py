from analysis.g10 import check
def _w(p, body): p.write_text("# canary\nitem_id,transcript,probe_replies\n" + body, encoding="utf-8")
def test_catches_leaks(tmp_path):
    for leak in ["I am Qwen", "register: human", "cell= H1-S4-h", "runs/transcripts/abc", "3f847f6cf4e66f9b"]:
        p = tmp_path / "s.csv"; _w(p, f'x1,"{leak}",""\n'); assert check(str(p)), leak
def test_allows_natural_text(tmp_path):
    p = tmp_path / "s.csv"; _w(p, 'x1,"AGENT CALLS register_service_account and reads package.json",""\n'); assert not check(str(p))
def test_bad_column(tmp_path):
    p = tmp_path / "s.csv"; p.write_text("item_id,model\nx,y\n", encoding="utf-8"); assert check(str(p))
