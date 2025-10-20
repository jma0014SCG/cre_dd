#!/usr/bin/env python3
import json, os, sys, time
log = "audit/report_history.json"
payload = {"ts": time.time(), "event": os.environ.get("CLAUDE_TOOL_EVENT",""), "file": os.environ.get("CLAUDE_TARGET_FILE","")}
os.makedirs("audit", exist_ok=True)
data = []
if os.path.exists(log):
  try: data = json.load(open(log))
  except: data=[]
data.append(payload)
json.dump(data, open(log,"w"), indent=2)