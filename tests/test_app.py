"""Smoke tests: every page renders without an exception, with and without data.

This is the single most valuable test in a hackathon. Run it before every push: `make test`.
"""

import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))
from core import data  # noqa: E402

needs_data = pytest.mark.skipif(
    not data.available_datasets(),
    reason="no dataset committed (add a small extract to data/demo/)",
)
PAGES = sorted(p.name for p in (APP / "pages").glob("*.py"))


def _run_page(page: str, with_data: bool = True) -> AppTest:
    at = AppTest.from_file(str(APP / "streamlit_app.py"), default_timeout=60)
    at.run()
    assert not at.exception, at.exception
    if page != "home.py":
        at.switch_page(str(APP / "pages" / page)).run()
    return at


@pytest.mark.parametrize("page", PAGES)
def test_page_renders(page):
    at = _run_page(page)
    assert not at.exception, [e.value for e in at.exception]


@needs_data
def test_dataset_loaded_by_default():
    at = _run_page("home.py")
    assert "df" in at.session_state


@needs_data
def test_model_trains_from_ui():
    at = _run_page("model.py")
    train = next(b for b in at.button if "Train" in b.label)
    train.click().run()
    assert not at.exception, [e.value for e in at.exception]
    assert "model" in at.session_state


@needs_data
def test_quick_clean_persists():
    at = _run_page("home.py")
    clean = next(b for b in at.button if "Quick clean" in b.label)
    clean.click().run()
    assert not at.exception
    assert at.session_state["df"].duplicated().sum() == 0
    at.run()  # a rerun must not reload the uncleaned file
    assert at.session_state["df"].duplicated().sum() == 0
