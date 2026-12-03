import argparse, json, pathlib, secrets, shutil, sys
p=argparse.ArgumentParser()
p.add_argument("--project", default=str(pathlib.Path.cwd()))
p.add_argument("--codex", default=shutil.which("codex") or "codex")
p.add_argument("--port", type=int, default=8765)
a=p.parse_args()
root=pathlib.Path(__file__).resolve().parent
config=root/"config.json"
if config.exists(): raise SystemExit("config.json already exists; edit it directly")
cfg={"project":str(pathlib.Path(a.project).resolve()),"codex":a.codex,"sandbox":"read-only","port":a.port,"rpc_port":a.port+1,"secret":secrets.token_urlsafe(32),"log":str(root/"communication.jsonl"),"summary":{"enabled":False,"threshold_chars":6000,"max_input_chars":12000}}
config.write_text(json.dumps(cfg,indent=2),encoding="utf8")
entry={"mcpServers":{"codex_bridge":{"command":sys.executable,"args":[str(root/"bridge.py"),"--config",str(config)],"timeoutSeconds":-1,"tools":{"codex_start":{"eager":False}}}}}
(root/"mcp_config.json").write_text(json.dumps(entry,indent=2),encoding="utf8")
print("Merge mcp_config.json into your MCP client configuration. Start: python bridge.py --config config.json --daemon")
