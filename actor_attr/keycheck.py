"""Exit 1 if the API key appears in any file to be committed (prints only paths)."""
import subprocess, sys
from dotenv import dotenv_values
k = dotenv_values(".env")["FIREWORKS_API_KEY"]
files = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True).stdout.split()
bad = [f for f in files if k in open(f, encoding="utf-8", errors="ignore").read()] if k else []
print("key found in:", bad) if bad else print("key absent from", len(files), "staged files")
sys.exit(1 if bad else 0)
