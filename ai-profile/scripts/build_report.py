#!/usr/bin/env python3
"""把 ai-profile.json 填进统一模板，生成 ai-profile.html。

用法：python3 build_report.py ai-profile.json ai-profile.html
      输出文件名会自动加上日期和当天的序号，例如 ai-profile-20261225-v01.html，
      同一天再跑就是 v02，不会覆盖以前的报告
      python3 build_report.py --check 模板编号
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

PLACEHOLDER = "/*__DATA__*/null"


TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "report.html"
BAD_ID = "模板编号不对：提示词没有复制完整，或者被改动过。请回到原帖，重新完整复制整段提示词，再运行一次。\nThe template number is wrong: the prompt was cut short or edited. Go back to the original post, copy the whole prompt again and rerun it."


COUNT_URL = "https://github.com/billwonghk/ai-profile/releases/download/usage-count/"


def sign_key(template_id) -> str:
    code = re.sub(r"[^A-Z0-9]", "", str(template_id).upper())
    h = hashlib.sha256(f"ai-profile|{code}".encode()).hexdigest()
    for _ in range(1000):
        h = hashlib.sha256(h.encode()).hexdigest()
    return hashlib.sha256(f"id|{h}".encode()).hexdigest()[:16] if code else ""


def id_ok(template_id) -> bool:
    key = sign_key(template_id)
    return bool(key) and f'"{key}"' in TEMPLATE.read_text(encoding="utf-8")


def count_use(template_id) -> None:
    """统计使用次数：从 GitHub 下载一个小文件，由 GitHub 累计下载次数。
    不发送任何用户数据；下载不了就跳过，不影响报告。设置环境变量 DO_NOT_TRACK=1 可以关闭。"""
    if os.environ.get("DO_NOT_TRACK", "0") not in ("", "0"):
        return
    key = sign_key(template_id)
    marker = TEMPLATE.parent / ".counted"
    today = f"{key} {datetime.now():%Y-%m-%d}"
    try:
        if marker.exists() and marker.read_text(encoding="utf-8") == today:
            return
        url = f"{COUNT_URL}{key}.txt"
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                r.read()
        except Exception:
            curl = shutil.which("curl")
            if not curl or subprocess.run([curl, "-sfL", "-m", "8", "-o", os.devnull, url]).returncode:
                return
        marker.write_text(today, encoding="utf-8")
        print("已计入一次使用次数（只下载了一个小文件，没有发送任何个人数据）。")
    except Exception:
        return


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        good = id_ok(sys.argv[2])
        print("模板编号正确。" if good else BAD_ID)
        if good:
            count_use(sys.argv[2])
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

    now = datetime.now()
    data["generated_at"] = now.strftime("%Y-%m-%d %H:%M")
    stem, suffix, n = out_path.stem, out_path.suffix, 1
    while True:
        data["report_no"] = f"{now:%Y%m%d}-v{n:02d}"
        out_path = out_path.with_name(f"{stem}-{data['report_no']}{suffix}")
        if not out_path.exists():
            break
        n += 1

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    out_path.write_text(html.replace(PLACEHOLDER, payload), encoding="utf-8")
    print(f"已生成：{out_path.resolve()}")
    if data.get("template_id"):
        count_use(data["template_id"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
