# Contributing to Python Tutor

Thank you for contributing! This guide covers the development workflow, coding standards, and release process.

## Development Setup

```bash
# Fork & clone
git clone https://github.com/PrateekT1987/AI-Python_Tutor.git
cd AI-Python_Tutor

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dev dependencies
pip install -r requirements.txt
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

## Running Tests

```bash
# Unit tests (headless)
QT_QPA_PLATFORM=offscreen pytest -q

# With coverage
QT_QPA_PLATFORM=offscreen pytest --cov=src --cov-report=term-missing

# Specific test file
QT_QPA_PLATFORM=offscreen pytest tests/test_widgets.py -v
```

## Code Style

- **Formatter:** Ruff (line length 100, double quotes)
- **Linter:** Ruff (`E`, `F`, `I`, `UP`, `B`, `C4`, `SIM`, `RUF`)
- **Type checker:** mypy (strict for `src/core`; UI modules are annotated incrementally)
- **Security:** Bandit

Run all checks:
```bash
ruff check src tests
ruff format src tests
# PyQt6's bundled .pyi files cannot be parsed by current mypy, so installed
# stubs are skipped and third-party imports are treated as Any.
mypy src --ignore-missing-imports
bandit -r src
```

## Commit Messages

Follow Conventional Commits:
```
feat: add scratchpad line numbers
fix: prevent API key leak in subprocess
refactor: split chat_widgets into modules
docs: add ADR for thread architecture
test: add timeout test for code execution
ci: add mypy to GitHub Actions
```

## Pull Request Process

1. Create feature branch from `main`
2. Write tests for new functionality
3. Ensure all checks pass locally
4. Open PR with description linking related issues
5. Address review comments
6. Squash merge (maintainers)

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for Architecture Decision Records (ADRs).

Key modules:
- `src/core/config.py` — settings with atomic 0600 save
- `src/core/workers/llm_worker.py` — streaming, retries, cancellation
- `src/ui/widgets/message_bubble.py` — rendering, code execution
- `src/ui/main_window.py` — window lifecycle, session persistence

## Adding a New Setting

1. Add field to `Config` dataclass in `src/core/config.py`
2. Add UI control in `SettingsDialog._setup_ui()` (`src/ui/main_window.py`)
3. Load/save in `SettingsDialog.load_settings()` / `apply_settings()`
4. Add migration if breaking (future: config schema version)

## Adding a Keyboard Shortcut

1. Add `QAction` or `QShortcut` in `MainWindow._setup_shortcuts()` or `_setup_menu()`
2. Connect to handler method
3. Document in README.md keyboard shortcuts table

## Code Execution Security

When modifying `MessageBubble._run_code()`:
- Never add to `_SECRET_ENV_VARS` removal list without review
- Keep `QTemporaryDir` per-run
- Keep 10s timeout with `SIGKILL` fallback
- Keep 6 KB output cap

## Release Process

1. Update version in `pyproject.toml` and `src/main.py`
2. Update CHANGELOG.md (future)
3. Tag: `git tag v2.x.x`
4. Push tag: `git push origin v2.x.x`
5. GitHub Actions builds wheels (future)
6. Create GitHub Release with notes
