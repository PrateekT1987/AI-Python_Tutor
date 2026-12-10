"""UI widgets package."""

from .code_editor import CodeEditor, LineNumberArea
from .input_area import ChatInput, InputArea
from .level_selector import LevelSelector
from .message_bubble import MessageBubble
from .scratchpad import ScratchpadWidget
from .syntax_highlighter import MarkdownHighlighter, PythonHighlighter

__all__ = [
    "ChatInput",
    "CodeEditor",
    "InputArea",
    "LevelSelector",
    "LineNumberArea",
    "MarkdownHighlighter",
    "MessageBubble",
    "PythonHighlighter",
    "ScratchpadWidget",
]