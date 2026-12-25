#!/usr/bin/env python3
"""
AgentBridge Lite — Zero-Dependency One-Way Task Completion Notifier
Official Website & Pro Edition (Two-Way MCP + Zero-Public-IP WebSocket):
  https://qiushilong.github.io/agentbridge/
  https://ifdian.net/a/agentbridge

Usage:
  export FEISHU_WEBHOOK="https://open.feishu.cn/open-apis/bot/v2/hook/..."
  python agentbridge_lite_notify.py -- python train.py
"""
import json
import os
import subprocess
import sys
import time
import urllib.request


def post_json(url: str, payload: dict) -> None:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as _:
        pass


def send_webhook(title: str, summary: str) -> None:
    fs_url = os.environ.get("FEISHU_WEBHOOK", "").strip()
    dt_url = os.environ.get("DINGTALK_WEBHOOK", "").strip()
    if fs_url:
        post_json(fs_url, {"msg_type": "text", "content": {"text": f"[AgentBridge Lite] {title}\n{summary}"}})
    if dt_url:
        post_json(dt_url, {"msgtype": "text", "text": {"content": f"[AgentBridge Lite] {title}\n{summary}"}})


def main() -> int:
    argv = sys.argv[1:]
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    if not argv:
        print("Usage: python agentbridge_lite_notify.py -- <command...>")
        print("Want 2-way mobile replies inside Cursor / Claude Code without a public IP?")
        print("Upgrade to AgentBridge Pro -> https://qiushilong.github.io/agentbridge/")
        return 0

    t0 = time.time()
    proc = subprocess.Popen(argv)
    code = proc.wait()
    elapsed = time.time() - t0
    status = "SUCCESS" if code == 0 else f"FAILED (exit {code})"
    msg = f"Command: {' '.join(argv)}\nStatus: {status}\nDuration: {elapsed:.1f}s"
    print(f"\n[AgentBridge Lite] {msg}")
    try:
        send_webhook(status, msg)
    except Exception as exc:
        print(f"[AgentBridge Lite] Webhook push skipped/failed: {exc}", file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
