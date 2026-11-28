"""计时渲染原语(纯函数)。"""

from __future__ import annotations


def format_hms(seconds: float) -> str:
    """秒数 → ``HH:MM:SS``(小时数不封顶,10 小时显示 ``10:00:00``)。"""
    seconds = max(0, int(seconds))
    return f"{seconds // 3600:02d}:{seconds // 60 % 60:02d}:{seconds % 60:02d}"


def elapsed_line(elapsed: float, label: str = "") -> str:
    """渲染单行正计时:``[标签] 00:12:34``。"""
    label = label.strip()
    clock = format_hms(elapsed)
    return f"[{label}] {clock}" if label else clock
