"""zhtrans — the translation toolchain for the Chinese edition of PBR.

The package is organised around one invariant:

    rendering the English units of a page must reproduce that page exactly

Everything else (splitting, translating, assembling, link rewriting) is
built on top of that, so a markup regression cannot slip through silently.
See README.md for the layout and the workflow.
"""

__version__ = "1.0.0"
