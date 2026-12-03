import json,sys
try:
    d=json.load(sys.stdin)
    text="当前反重力会话 owner="+d["conversationId"]+"，工作目录="+str(d.get("cwd") or d.get("workspacePaths") or "未指定")+"。调用 Codex Bridge 时始终传 owner；首次按需传绝对 project 与 permission，后续仅传 owner 和新增 prompt。"
    print(json.dumps({"injectSteps":[{"systemMessage":{"systemMessage":text}}]},ensure_ascii=True))
except Exception:
    print("{}")
