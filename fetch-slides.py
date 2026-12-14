#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch-slides.py —— 从官方公开渠道取回课堂截图（不随本仓库分发）

## 为什么要这个脚本

本仓库**不分发** Stanford CS193T 的幻灯片与作业原件。原因：
  · 课程站 FAQ 只说明"旁听者可访问网站材料"，未授权再分发；
  · 这门课 L09 讲的就是 copyright / 同意 / 署名 / 报酬——把它自己的幻灯片
    打包分发，与课程所教的内容相悖。

所以我们只发布自己写的分析材料，幻灯片请你自己从官方公开链接取。
本脚本负责把"取"这一步自动化。

## 取什么、从哪取

`slides.json` 里记录了每讲的 Google Slides ID。这些 ID 来自课程官方页面的
"Lecture Slides" 链接——本来就是公开的（课程站 web.stanford.edu/class/cs193t）。
导出接口 `docs.google.com/presentation/d/<ID>/export/pdf` 对公开分享的幻灯片有效。

## 用法

```bash
python -m pip install pymupdf           # 一次

python fetch-slides.py                  # 全部 9 讲，输出到 _src/shots/
python fetch-slides.py L01 L06          # 只取指定讲
python fetch-slides.py --pdf-only       # 只下 PDF 不切图
```

取完后，`notes_图解/` 里的 Markdown 就能正常显示图片；
`visual/L0X_图解.html` 里的占位图需要重跑一次内嵌（见下方提示）。

## 内嵌图为空的 HTML 怎么办

仓库里的 6 份 `visual/L0X_图解.html` 为了控制体积、也为了不二次分发，
把内嵌截图换成了 1x1 占位。取回截图后，跑：

```bash
python fetch-slides.py --embed       # 把 _src/shots/ 里的图重新内嵌回 HTML
```
"""

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SLIDES_JSON = os.path.join(HERE, "slides.json")


def load_spec():
    with open(SLIDES_JSON, encoding="utf-8") as f:
        return json.load(f)


def curl(url, out, timeout=300):
    r = subprocess.run(["curl", "-skL", "--max-time", str(timeout), url, "-o", out],
                       capture_output=True, text=True)
    return os.path.exists(out) and os.path.getsize(out) > 50000


def fetch_one(key, deck_id, out_root, pdf_only=False, dpi=130):
    out_dir = os.path.join(out_root, key)
    os.makedirs(out_dir, exist_ok=True)
    pdf = os.path.join(out_dir, f"{key}.pdf")

    if not os.path.exists(pdf) or os.path.getsize(pdf) < 50000:
        url = f"https://docs.google.com/presentation/d/{deck_id}/export/pdf"
        if not curl(url, pdf):
            print(f"  ✗ {key}: 导出失败。检查该讲的分享链接是否仍公开")
            return 0
    size_mb = os.path.getsize(pdf) / 1e6
    print(f"  {key}: PDF {size_mb:.1f}MB", end="")

    if pdf_only:
        print(" (只下 PDF)")
        return 1

    try:
        import fitz
    except ImportError:
        print("  ✗ 需要 PyMuPDF：python -m pip install pymupdf")
        return 0

    doc = fitz.open(pdf)
    n = 0
    for i in range(doc.page_count):
        p = os.path.join(out_dir, f"s{i+1:02d}.png")
        if not os.path.exists(p):
            doc[i].get_pixmap(dpi=dpi).save(p)
            n += 1
    print(f" → {doc.page_count} 页截图（新增 {n}）")
    return doc.page_count


def embed_back(html_root, shots_root):
    """
    把 _src/shots/ 里的截图重新内嵌回 HTML（替换占位）。

    这一步在你取回截图后手动跑，产出的 HTML 是自包含的（体积会变大）。
    """
    import base64
    ph = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
    done = 0
    for fn in sorted(os.listdir(html_root)):
        if "_图解" not in fn or not fn.endswith(".html"):
            continue
        key = fn[:3]
        d = os.path.join(shots_root, key)
        if not os.path.isdir(d):
            print(f"  跳过 {fn}（没有 {key} 的截图）")
            continue
        html_p = os.path.join(html_root, fn)
        t = open(html_p, encoding="utf-8").read()
        # 按出现顺序对应 s01, s02...（与生成时的顺序一致）
        idx = [0]

        def sub(_m):
            idx[0] += 1
            png = os.path.join(d, f"s{idx[0]:02d}.png")
            if not os.path.exists(png):
                return ph
            b64 = base64.b64encode(open(png, "rb").read()).decode()
            return f"data:image/png;base64,{b64}"

        t2 = re.sub(re.escape(ph), sub, t)
        open(html_p, "w", encoding="utf-8").write(t2)
        print(f"  {fn}: 内嵌 {idx[0]} 张 → {os.path.getsize(html_p)//1024}KB")
        done += 1
    return done


def main(argv):
    spec = load_spec()
    course = os.path.dirname(HERE)  # 仓库根
    shots_root = os.path.join(course, "_src", "shots")

    if "--embed" in argv:
        print("把截图重新内嵌回 HTML：")
        n = embed_back(os.path.join(course, "visual"), shots_root)
        print(f"\n完成 {n} 份。注意：内嵌后 HTML 会变大（每份 4-8MB）。")
        return 0

    pdf_only = "--pdf-only" in argv
    keys = [a for a in argv[1:] if not a.startswith("-")]

    print("从官方公开链接取幻灯片：")
    print(f"  输出目录：{shots_root}")
    print()
    total = 0
    for key, deck in spec.items():
        if keys and key not in keys:
            continue
        n = fetch_one(key, deck["id"], shots_root, pdf_only)
        total += n
    print()
    print(f"合计 {total} 页")
    if not pdf_only and total:
        print()
        print("截图已就位。")
        print(" · notes_图解/*.md 现在可以直接看图")
        print(" · HTML 里的占位图，跑 `python fetch-slides.py --embed` 重新内嵌")
    return 0 if total else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
