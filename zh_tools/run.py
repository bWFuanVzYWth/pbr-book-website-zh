"""Run the toolchain from the repository root: python zh_tools/run.py <cmd>."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from zhtrans.__main__ import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
