"""stopwatch —— 零依赖的正计时秒表命令行工具(会话 JSON 记录)。

::

    from stopwatch import format_hms, SessionStore

    print(format_hms(3725))
"""

from stopwatch.core.sessions import SessionStore
from stopwatch.core.timer import format_hms

__version__ = "1.0.0"

__all__ = ["SessionStore", "format_hms", "__version__"]
