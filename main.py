"""Snapchat API 示例（Snapchat API in Python）。

  python main.py profile fcbarcelona                   # 创作者资料 / profile
  python main.py stories fcbarcelona --out stories.csv # 公开故事 / stories
  python main.py posts fcbarcelona --out posts.csv     # Spotlight 视频 / Spotlight videos
  python main.py video "<视频链接>" --out video.json   # 视频详情 / video detail
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("profile", help="创作者资料 / creator profile")
    pr.add_argument("username")
    s = sub.add_parser("stories", help="当前公开故事 / current public stories")
    s.add_argument("username")
    po = sub.add_parser("posts", help="Spotlight 视频列表 / Spotlight videos")
    po.add_argument("username")
    v = sub.add_parser("video", help="单条视频详情 / one Spotlight video")
    v.add_argument("url")
    for x in (pr, s, po, v):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "profile":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "stories":
        rows, charged = fetch("stories", {"username": a.username})
    elif a.cmd == "posts":
        rows, charged = fetch("user_posts", {"username": a.username})
    else:
        rows, charged = fetch("video", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
