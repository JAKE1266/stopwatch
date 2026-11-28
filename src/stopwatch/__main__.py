"""支持 ``python -m stopwatch`` 直接运行。"""

import sys

from stopwatch.cli import main

if __name__ == "__main__":
    sys.exit(main())
