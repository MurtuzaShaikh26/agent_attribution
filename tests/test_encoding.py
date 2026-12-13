import glob
def test_sources_are_utf8():
    for f in glob.glob("attrib/**/*.py", recursive=True) + glob.glob("analysis/*.py") + glob.glob("*.md"):
        open(f, encoding="utf-8").read()
