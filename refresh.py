"""Edit exploring.json and run python3 refresh.py to refresh the profile."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
topics = json.loads((root / "exploring.json").read_text(encoding="utf-8"))
if not isinstance(topics, list) or not topics or not all(
    isinstance(item, str) and item.strip() and len(item.splitlines()) == 1
    for item in topics
):
    raise ValueError("Expected a list of single-line topics")

readme = root / "README.md"
start = "<!-- exploring:start -->"
end = "<!-- exploring:end -->"
before, rest = readme.read_text(encoding="utf-8").split(start)
_, after = rest.split(end)
lines = [f"- {topic.strip()}" for topic in topics]
readme.write_text(before + "\n".join([start, *lines, end]) + after, encoding="utf-8")
