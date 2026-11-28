"""秒表会话 JSON 存储(临时文件 + 原子替换,与 pomo 同款做法)。"""

from __future__ import annotations

import json
import os
from datetime import date, datetime
from pathlib import Path

DEFAULT_PATH = Path.home() / ".stopwatch" / "sessions.json"


class SessionStore:
    """一个 JSON 文件对应的秒表会话存储。"""

    def __init__(self, path=None):
        self.path = Path(path) if path else DEFAULT_PATH
        self.data = {"sessions": []}
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"会话文件损坏,不是合法 JSON:{self.path}({exc})") from exc
        sessions = []
        for item in raw.get("sessions", []):
            sessions.append({
                "start": str(item["start"]),
                "seconds": int(item["seconds"]),
                "label": str(item.get("label", "")),
            })
        self.data = {"sessions": sessions}

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2),
                       encoding="utf-8")
        os.replace(tmp, self.path)

    def add(self, start: datetime, seconds: int, label: str = "") -> dict:
        """记录一次计时并落盘。``seconds`` 为正整数。"""
        if not isinstance(seconds, int) or seconds <= 0:
            raise ValueError(f"秒数必须为正整数:{seconds!r}")
        record = {
            "start": start.replace(microsecond=0).isoformat(sep=" "),
            "seconds": seconds,
            "label": label.strip(),
        }
        self.data["sessions"].append(record)
        self.save()
        return record

    def records(self, day: date | None = None) -> list:
        """按开始日期过滤(升序);``day`` 缺省返回全部。"""
        result = []
        for record in self.data["sessions"]:
            if day is not None and not record["start"].startswith(day.isoformat()):
                continue
            result.append(record)
        return sorted(result, key=lambda r: r["start"])

    def stats(self, day: date | None = None) -> dict:
        """统计:当日与累计的次数 / 总秒数 / 按标签汇总。"""
        all_records = self.records()
        day_records = self.records(day=day or date.today())

        def summarize(records: list) -> dict:
            by_label: dict = {}
            for record in records:
                key = record["label"] or "(无标签)"
                count, seconds = by_label.get(key, (0, 0))
                by_label[key] = (count + 1, seconds + record["seconds"])
            ordered = {label: {"count": c, "seconds": s}
                       for label, (c, s) in sorted(by_label.items(),
                                                   key=lambda kv: -kv[1][1])}
            return {
                "count": len(records),
                "seconds": sum(r["seconds"] for r in records),
                "by_label": ordered,
            }

        return {
            "day": (day or date.today()).isoformat(),
            "today": summarize(day_records),
            "total": summarize(all_records),
        }
