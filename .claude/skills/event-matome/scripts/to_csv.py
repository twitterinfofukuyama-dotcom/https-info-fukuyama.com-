#!/usr/bin/env python3
"""イベント一覧のJSONを、スプレッドシート取り込み用のCSVに変換する。

使い方:
    python3 -I to_csv.py events.json events.csv

events.json はイベントの配列。各イベントは次のキーを持つ（No は自動で振る）:

    [
      {
        "area": "福山市",
        "category": "祭り",
        "name": "備後一宮 吉備津神社 市立大祭",
        "date": "11/20（金）〜11/23（月・祝）",
        "time": "10:00〜",
        "venue": "備後一宮 吉備津神社",
        "address": "広島県福山市新市町宮内400",
        "fee": "入場無料",
        "parking": "神社駐車場・臨時駐車場",
        "contact": "0847-51-3395（吉備津神社 社務所）",
        "appeal": "数百の露店が並ぶ秋祭り",
        "notes": "期間中8:00〜18:00は境内に車で入れない",
        "url": "https://bingokibitujinja.com/news/"
      }
    ]

name と date は必須。ほかのキーは省略すると空欄になる。
"""
import csv
import json
import sys

COLUMNS = [
    ("No", None),
    ("エリア", "area"),
    ("カテゴリ", "category"),
    ("イベント名", "name"),
    ("日程", "date"),
    ("時間", "time"),
    ("会場", "venue"),
    ("住所", "address"),
    ("料金", "fee"),
    ("駐車場", "parking"),
    ("問い合わせ", "contact"),
    ("魅力", "appeal"),
    ("注意事項", "notes"),
    ("参照URL", "url"),
]
REQUIRED = ("name", "date")


def main(argv):
    if len(argv) != 3 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(argv) > 1 and argv[1] in ("-h", "--help") else 2
    src, dst = argv[1], argv[2]
    with open(src, encoding="utf-8") as f:
        events = json.load(f)
    if not isinstance(events, list):
        print("エラー: JSONの最上位はイベントの配列にしてください", file=sys.stderr)
        return 1
    problems = []
    for i, ev in enumerate(events, 1):
        missing = [k for k in REQUIRED if not str(ev.get(k, "")).strip()]
        if missing:
            problems.append(f"{i}件目: {', '.join(missing)} がありません")
    if problems:
        print("エラー:\n" + "\n".join(problems), file=sys.stderr)
        return 1
    with open(dst, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([c for c, _ in COLUMNS])
        for i, ev in enumerate(events, 1):
            w.writerow([i] + [str(ev.get(k, "") or "") for _, k in COLUMNS[1:]])
    print(f"{len(events)}件を書き出しました: {dst}")
    if len(events) != 15:
        print(f"注意: 件数が15件ではありません（{len(events)}件）", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
