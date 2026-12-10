# Architecture Decision Records (ADRs)

## ADR-001: PyQt6 for Desktop GUI
**Date:** 2024-10-31
**Status:** Accepted

### Context
Need a native desktop GUI framework for Python with good performance, native look/feel, and WebEngine support for future features.

### Decision
Use PyQt6 (Qt6 bindings) over alternatives:
- Tkinter: too limited for rich markdown/code rendering
- PySide6: similar but less community momentum
- Electron/Tauri: would require Node.js, larger bundle
- Dear PyGui: immature, no WebEngine

### Consequences
- LGPL licensing (dynamic linking acceptable)
- ~50 MB bundle size with PyInstaller
- Excellent rich text (QTextBrowser) and syntax highlighting support

---

## ADR-002: OpenRouter as LLM Provider
**Date:** 2024-10-31
**Status:** Accepted

### Context
Need a unified API for multiple LLM models (GPT-4, Claude, Llama, Nemotron, etc.) with streaming support.

### Decision
Use OpenRouter as the sole provider abstraction:
- Single API key for 100+ models
- OpenAI-compatible SSE streaming
- Pay-per-use, no monthly commitment
- Fallback models via routing

### Consequences
- Vendor lock-in to OpenRouter API format
- Network dependency (no local-only mode yet)
- Rate limits vary by model

---

## ADR-003: QProcess for Code Execution
**Date:** 2024-10-31
**Status:** Accepted

### Context
Users want to run code snippets from chat. Must be secure (no API key leakage) and isolated.

### Decision
Use `QProcess` with per-run temporary directory and sanitized environment:
- Per-run `QTemporaryDir` (auto-cleanup)
- Environment sanitization: strip `OPENROUTER_API_KEY`, `TAVILY_API_KEY`, etc.
- 10-second timeout with SIGKILL fallback
- Merged stdout/stderr, 6 KB output cap

### Consequences
- No persistent state between runs (no REPL)
- Requires Python interpreter on PATH
- No Windows-specific sandbox (Job Objects) yet

---

## ADR-004: Configuration Precedence
**Date:** 2024-10-31
**Status:** Accepted

### Context
Settings come from environment variables (loaded at startup via python-dotenv) and user-edited GUI config.

### Decision
Explicit precedence (highest wins):
1. Saved GUI config (`~/.config/python-tutor/config.json`, 0600)
2. Environment variables
3. Hardcoded defaults

### Consequences
- User GUI changes persist across restarts
- Environment variables only seed initial defaults
- No config schema versioning yet (ADR needed)

---

## ADR-005: Thread Architecture
**Date:** 2024-10-31
**Status:** Accepted

### Context
LLM streaming must not block the GUI. Multiple concurrent operations possible.

### Decision
- `LLMWorker` (QObject) moved to `LLMThread` (QThread)
- Signals: `token_received`, `answer_finished`, `error`, `cancelled`, `status`
- `ConnectionTestThread` for settings validation
- Track all threads in `MainWindow._threads: set[LLMThread]`
- Graceful shutdown: cancel → 4s wait → `terminate()` → `wait(500ms)`

### Consequences
- No `QRunnable`/`QThreadPool` (simpler signal ownership)
- Single active request at a time (by design)
- Thread cleanup on app close

---

## ADR-006: Markdown → HTML Pipeline
**Date:** 2024-10-31
**Status:** Accepted

### Context
LLM responses are markdown. Qt rich text supports HTML subset.

### Decision
Custom parser → block/inline → HTML renderer (no external markdown lib at render time):
- `parse_blocks()` → `Block(kind, value, lang?)`
- `render_text_html()` → headings, lists, tables, blockquotes, links
- Code blocks → Pygments HTML (`HtmlFormatter(style="monokai")`)
- Tables → HTML `<table>` with escaped content
- Output HTML → `QTextBrowser.setHtml()`

### Consequences
- No CommonMark compliance guarantee
- HTML sanitization: only `http/https/mailto` links allowed
- Tables render as fixed-layout HTML (may clip on narrow windows)

---

## ADR-007: Centred Readable Column
**Date:** 2024-10-31
**Status:** Accepted

### Context
Ultra-wide monitors make full-width text unreadable.

### Decision
Chat column = `min(viewport * 0.75, 900px)`, centered with symmetric margins.
- Assistant bubbles: fill column width
- User bubbles: hug content, right-aligned
- Input area mirrors column margins
- Resize debounced (120ms)

### Consequences
- Consistent right edge like Discord/ChatGPT
- Horizontal scrollbar only for overlong code lines
- Margins grow on ultra-wide (3000px → 1050px side margins)

---

## ADR-008: Logging with structlog
**Date:** 2024-10-31
**Status:** Accepted

### Context
Need structured, rotatable logs for production debugging.

### Decision
`structlog` + stdlib `logging` with `RotatingFileHandler` (5 MB × 3):
- `configure_logging()` called at startup
- `get_logger(__name__)` per module
- JSON output opt-in via `PYTHON_TUTOR_LOG_JSON=1`
- Global `sys.excepthook` logs uncaught exceptions + shows dialog

### Consequences
- Log file: `~/.local/state/python-tutor/logs/python-tutor.log`
- No external log shipper (ELK, Loki) yet
- No correlation IDs for request tracing
