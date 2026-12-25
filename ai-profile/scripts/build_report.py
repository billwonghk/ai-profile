#!/usr/bin/env python3
"""把 ai-profile.json 填进统一模板，生成 ai-profile.html。

用法：python3 build_report.py ai-profile.json ai-profile.html
      python3 build_report.py --check 模板编号
"""
import hashlib
import json
import re
import sys
from pathlib import Path

PLACEHOLDER = "/*__DATA__*/null"


TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "report.html"
BAD_ID = "模板编号不对：提示词没有复制完整，或者被改动过。请回到原帖，重新完整复制整段提示词，再运行一次。\nThe template number is wrong: the prompt was cut short or edited. Go back to the original post, copy the whole prompt again and rerun it."


def id_ok(template_id) -> bool:
    code = re.sub(r"[^A-Z0-9]", "", str(template_id).upper())
    h = hashlib.sha256(f"ai-profile|{code}".encode()).hexdigest()
    for _ in range(1000):
        h = hashlib.sha256(h.encode()).hexdigest()
    key = hashlib.sha256(f"id|{h}".encode()).hexdigest()[:16]
    return bool(code) and f'"{key}"' in TEMPLATE.read_text(encoding="utf-8")


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        good = id_ok(sys.argv[2])
        print("模板编号正确。" if good else BAD_ID)
        return 0 if good else 1
    if len(sys.argv) != 3:
        print("用法：python3 build_report.py <数据.json> <输出.html>")
        return 1
    data_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])

    data = json.loads(data_path.read_text(encoding="utf-8"))
    items = data.get("items")
    if not isinstance(items, list) or len(items) != 30:
        print(f"数据不完整：items 应该有 30 条，现在是 {len(items) if isinstance(items, list) else 0} 条。")
        return 1

    if data.get("template_id") and not id_ok(data["template_id"]):
        print(BAD_ID)
        return 1

    html = TEMPLATE.read_text(encoding="utf-8")
    if html.count(PLACEHOLDER) != 1:
        print("模板异常：找不到数据占位符。")
        return 1

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    out_path.write_text(html.replace(PLACEHOLDER, payload), encoding="utf-8")
    print(f"已生成：{out_path.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
