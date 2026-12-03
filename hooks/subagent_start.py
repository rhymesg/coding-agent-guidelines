"""Print SubagentStart hook output that adds the given files to a subagent's context."""
import json
import sys

root, files = sys.argv[1], sys.argv[2:]
header = f"Plugin root: {root}. Resolve relative links in this guidance from that directory."
text = "\n\n".join([header] + [open(f"{root}/{f}", encoding="utf-8").read() for f in files])
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": text}}))
