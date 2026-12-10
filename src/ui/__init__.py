"""UI package for Python Tutor."""

from __future__ import annotations

from .main_window import MainWindow
from .widgets import (
    ChatInput,
    CodeEditor,
    InputArea,
    LevelSelector,
    LineNumberArea,
    MarkdownHighlighter,
    MessageBubble,
    PythonHighlighter,
    ScratchpadWidget,
)

__all__ = [
    "ChatInput",
    "CodeEditor",
    "InputArea",
    "LevelSelector",
    "LineNumberArea",
    "MainWindow",
    "MarkdownHighlighter",
    "MessageBubble",
    "PythonHighlighter",
    "ScratchpadWidget",
]