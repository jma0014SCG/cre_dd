import json, os, time
log = "audit/tool_usage_log.json"
rec = {"ts": time.time(), "tool": os.environ.get("CLAUDE_TOOL_NAME",""), "args": os.environ.get("CLAUDE_TOOL_ARGS","")}
os.makedirs("audit", exist_ok=True)
hist = []
if os.path.exists(log):
  try: hist = json.load(open(log))
  except: hist=[]
hist.append(rec)
json.dump(hist, open(log,"w"), indent=2)