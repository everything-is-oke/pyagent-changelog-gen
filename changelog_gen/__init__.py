"""Intelligent changelog generator that categorizes commits, detects breaking changes, and produces release notes in Keep a Changelog format"""

from .core import ChangelogGen

__all__ = ["ChangelogGen"]
__version__ = "1.0.0"
