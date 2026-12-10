"""Entry point: ``python3 -m demo run``."""

import sys

if sys.version_info < (3, 11):  # noqa: UP036 - say so plainly on an older interpreter
    sys.exit("The demo needs Python 3.11 or newer.")

from demo.cli import main

sys.exit(main())
