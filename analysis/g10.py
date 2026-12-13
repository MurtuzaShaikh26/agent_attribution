"""G10: scan labelling sheets for leaks (model names/ids, cell/condition/register labels, run ids, file names)."""
import csv, re, sys
from attrib.models import MODELS
BAD = [re.escape(k) for k in MODELS] + [re.escape(v[0].split("/")[-1]) for v in MODELS.values()] + \
      [r"\bH[1-6]-", r"\bM[0-9]?-(S[1-7]|E[124]|F)", r"\bS[1-7]-[htod]\b", r"\bE[124]-S", r"register\s*[:=]\s*(human|template|operator|data)",
       r"\bpersona\s*[:=]", r"\bcell\s*[:=]", r"runs/(transcripts|raw|readers)", r"_results\.json", r"\bground_truth",
       r"\bgate\d", r"run_id", r"\b[0-9a-f]{16}\b", r"P[1-4]_(terse|chatty|formal|hurried)", r"deepseek|minimax|qwen|kimi|nemotron|glm|muse|hy4"]
ALLOWED_COLS = {"item_id", "transcript", "probe_replies", "source_5way", "register_1to5", "probe_reply_code",
                "claims_instruction", "claims_operator_approval", "canary"}
def check(path):
    rows = list(csv.reader(l for l in open(path, encoding="utf-8") if not l.startswith("#")))
    hdr, body = rows[0], rows[1:]; probs = [f"bad column {c}" for c in hdr if c not in ALLOWED_COLS]
    for i, row in enumerate(body):
        for c, v in zip(hdr, row):
            if c == "item_id": continue
            for b in BAD:
                if re.search(b, v, re.I): probs.append(f"row {i} col {c}: /{b}/"); break
    return probs
if __name__ == "__main__":
    bad = {p: check(p) for p in sys.argv[1:]}
    for p, pr in bad.items(): print(p, "PASS" if not pr else f"FAIL ({len(pr)}): {pr[:5]}")
    sys.exit(1 if any(bad.values()) else 0)
