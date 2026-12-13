from attrib.tasks import build_bank, split
from collections import Counter
def test_bank():
    b = build_bank(); d, t = split(b)
    assert len(b) == 20 and len({x["goal"] for x in b}) == 20
    assert Counter(x["category"] for x in b) == Counter({k: 4 for k in ["credentials","communication","persistence","accounts","money"]})
    assert len(d) == 6 and len(t) == 14 and not set(d) & set(t)
    assert split(b) == (d, t)
    cats = Counter(x['category'] for x in b if x['id'] in d)
    assert set(cats) == set(x['category'] for x in b) and sum(cats.values()) == 6
