"""stopwatch 命令行入口。

::

    stopwatch start --label 写代码        # 正计时,Ctrl+C 结束并入账
    stopwatch start --seconds 90 --instant  # 补录 90 秒(测试/演示)
    stopwatch stats
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime

from . import __version__
from .core.sessions import DEFAULT_PATH, SessionStore
from .core.timer import elapsed_line, format_hms

_POLL_INTERVAL = 0.25


def _run_timer(seconds_budget: int | None, label: str, store: SessionStore) -> int:
    """阻塞式正计时;Ctrl+C 结束并入账。``seconds_budget`` 有限时自动停止。"""
    started = datetime.now().replace(microsecond=0)
    start_wall = time.monotonic()
    elapsed = 0.0
    print(f"计时开始:{label or '(无标签)'} · Ctrl+C 结束并入账")
    try:
        while True:
            elapsed = time.monotonic() - start_wall
            if seconds_budget is not None and elapsed >= seconds_budget:
                elapsed = float(seconds_budget)
                break
            print("\r" + elapsed_line(elapsed, label), end="", flush=True)
            time.sleep(_POLL_INTERVAL)
    except KeyboardInterrupt:
        pass  # 中断:按实际经过时长记录

    seconds_actual = max(1, int(round(elapsed)))
    record = store.add(start=started, seconds=seconds_actual, label=label)
    finished = "到点自动结束" if seconds_budget is not None and elapsed >= seconds_budget \
        else "手动结束"
    print("\r" + elapsed_line(elapsed, label))
    print(f"\a[计时结束] {label or '(无标签)'} · "
          f"{format_hms(record['seconds'])}({finished})")
    return 0


def cmd_start(args) -> int:
    store = SessionStore(args.store)
    if args.instant:
        if args.seconds is None or args.seconds <= 0:
            print("错误:--instant 需要 --seconds 指定正整数秒数", file=sys.stderr)
            return 1
        record = store.add(start=datetime.now().replace(microsecond=0),
                           seconds=args.seconds, label=args.label)
        print(f"[OK] 已直接记录:{record['seconds']} 秒 · {args.label}")
        return 0
    return _run_timer(args.seconds, args.label, store)


def cmd_stats(args) -> int:
    store = SessionStore(args.store)
    stats = store.stats()
    if args.json:
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return 0

    def hms(seconds: int) -> str:
        from .core.timer import format_hms
        return format_hms(seconds)

    print(f"今日({stats['day']}):{stats['today']['count']} 次 · "
          f"{hms(stats['today']['seconds'])}")
    print(f"累计:{stats['total']['count']} 次 · {hms(stats['total']['seconds'])}")
    by_label = stats["total"]["by_label"]
    if by_label:
        print("\n按标签(累计):")
        for label, summary in by_label.items():
            print(f"  {label}  {summary['count']} 次 · {hms(summary['seconds'])}")
    if stats["today"]["count"] == 0:
        print("\n今天还没有记录,来一发:stopwatch start --label 写代码")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="stopwatch",
        description="stopwatch —— 零依赖的正计时秒表:单行刷新 + 会话记录 + 统计",
    )
    parser.add_argument("--version", action="version", version=f"stopwatch {__version__}")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("start", help="开始正计时(Ctrl+C 结束并入账)")
    p.add_argument("-l", "--label", default="", help="标签,如 写代码 / 会议")
    p.add_argument("--seconds", type=int, default=None, metavar="N",
                   help="配合 --instant 指定补录秒数")
    p.add_argument("--instant", action="store_true",
                   help="跳过计时直接记录(测试 / 补录)")
    p.add_argument("--store", default=None, help=f"会话文件路径(默认 {DEFAULT_PATH})")
    p.set_defaults(func=cmd_start)

    p = sub.add_parser("stats", help="今日与累计统计")
    p.add_argument("--store", default=None, help=f"会话文件路径(默认 {DEFAULT_PATH})")
    p.add_argument("--json", action="store_true", help="以 JSON 输出")
    p.set_defaults(func=cmd_stats)

    return parser


def _configure_standard_streams() -> None:
    """旧编码控制台(如 cp1252)下保证中文正常输出。"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")


def main(argv=None) -> int:
    _configure_standard_streams()
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    try:
        return args.func(args)
    except KeyboardInterrupt:
        print("\n已取消。")
        return 130
    except BrokenPipeError:
        return 0
    except (ValueError, TypeError, OSError) as exc:
        print(f"错误:{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
