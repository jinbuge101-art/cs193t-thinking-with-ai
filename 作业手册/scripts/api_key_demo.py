#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A8 认证练习：一个只监听回环地址的假 API 服务端 + 内置客户端。

用途：让你亲眼看到「缺 Key → 401、错 Key → 401、对 Key → 200」这条边界。
课程 L07 讲了 API key 是什么、怎么泄漏；这个脚本让你在自己机器上把那条边界跑一遍。

它是什么：
  - 一个本地 HTTP 服务，只认一个临时教学 Key
  - 一个内置客户端，依次用三种方式请求，打印状态码

它不是什么：
  - 不是真实供应商端点，不联网，不需要你购买任何 Key
  - 不是用来测试别人系统的工具

跑法：
  python 作业手册/scripts/api_key_demo.py

预期输出：
  缺 Key    → 401
  错误 Key  → 401
  正确 Key  → 200 {"ok": true, ...}

设计上的两个教学点：
  1. 服务端只监听 127.0.0.1 —— 这是「最小暴露面」的具体做法
  2. 客户端把 Key 放在请求头里、不放在 URL 里 —— URL 会进日志、进 Referer
"""

import http.server
import json
import os
import secrets
import socket
import threading
import time
import urllib.error
import urllib.request

# 教学用的临时 Key。每次运行现生成，不落盘、不复用。
# 真实系统里，这个值应该只在服务端的环境变量里，绝不出现在客户端代码中。
DEMO_KEY = "demo-" + secrets.token_hex(8)

HOST = "127.0.0.1"


def pick_port() -> int:
    """
    选一个 5 位数的空闲端口。

    规则来自本项目约定：不用 8xxx 段（常被占用），5-6 位由系统分配。
    这里用 bind(0) 让内核给一个空闲端口，再检查位数。
    """
    for _ in range(20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, 0))
            port = s.getsockname()[1]
        if 10000 <= port <= 65535:
            return port
    raise RuntimeError("没找到合适的 5 位端口")


PORT = pick_port()


class DemoHandler(http.server.BaseHTTPRequestHandler):
    """只做一件事：检查 Authorization 头，对了给 200，不对给 401。"""

    def _reply(self, code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path != "/v1/echo":
            self._reply(404, {"error": "not_found"})
            return

        auth = self.headers.get("Authorization", "")
        expected = f"Bearer {DEMO_KEY}"

        if not auth:
            # 缺 Key：这是最常见的"忘配置"情形
            self._reply(401, {"error": "missing_api_key"})
            return
        if auth != expected:
            # 错 Key：这里故意不回显收到的值，避免把用户名/Key 写进日志
            self._reply(401, {"error": "invalid_api_key"})
            return

        self._reply(200, {"ok": True, "note": "you passed the boundary"})

    def log_message(self, fmt, *args) -> None:
        # 静音默认日志，避免刷屏；真实服务应记录结构化日志（但不记 Key）
        pass


def start_server() -> http.server.HTTPServer:
    srv = http.server.HTTPServer((HOST, PORT), DemoHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def call(label: str, auth_header: str | None) -> int:
    """发一次请求，打印状态码。返回状态码方便断言。"""
    url = f"http://{HOST}:{PORT}/v1/echo"
    req = urllib.request.Request(url)
    if auth_header is not None:
        req.add_header("Authorization", auth_header)

    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            code = resp.status
            body = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        code = e.code
        body = e.read().decode("utf-8")

    print(f"  {label:12s} → {code}  {body}")
    return code


def main() -> int:
    print("=" * 58)
    print("A8 · API Key 边界练习")
    print("=" * 58)
    print(f"服务端: http://{HOST}:{PORT}  (只监听回环地址)")
    print(f"教学 Key: {DEMO_KEY[:12]}…  (本次运行临时生成)")
    print()

    srv = start_server()
    time.sleep(0.3)  # 等线程起来

    # 把端口写下来，方便你手动 curl 复现
    port_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo_port.txt")
    with open(port_file, "w", encoding="utf-8") as f:
        f.write(str(PORT))

    print("三次请求：")
    c1 = call("缺 Key", None)
    c2 = call("错误 Key", "Bearer wrong-key-12345")
    c3 = call("正确 Key", f"Bearer {DEMO_KEY}")
    print()

    # 这是练习的核心：三个状态码必须正好是 401 / 401 / 200
    expected = (401, 401, 200)
    actual = (c1, c2, c3)
    if actual == expected:
        print(f"✓ 边界符合预期 {expected}")
        print()
        print("现在你亲手确认了：")
        print("  · 服务端只认一个 Key，不给就拒")
        print("  · Key 放在 Authorization 头里，不出现在 URL")
        print("  · 你这个假服务只绑 127.0.0.1，外部访问不到")
        print()
        print(f"想手动复现？服务已停，用这条命令重跑一个：")
        print(f'  python 作业手册/scripts/api_key_demo.py')
        rc = 0
    else:
        print(f"✗ 边界不符：期望 {expected}，实际 {actual}")
        rc = 1

    srv.shutdown()
    print()
    print(f"端口已写入: {port_file}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
