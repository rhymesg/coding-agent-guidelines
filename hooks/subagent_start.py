"""Print SubagentStart hook output that adds the given files to a subagent's context."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
parts = []
for name in sys.argv[2:]:
    path = root / name
    parts.append(f"{path} follows. Resolve its relative links from {path.parent}.\n\n{path.read_text(encoding='utf-8')}")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": "\n\n".join(parts)}}))
