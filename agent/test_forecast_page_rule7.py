"""Audit 12-29: forecast.html (Aug 14) said "no live trade without a proper backtest", which reads as if a backtest
were enough. The firm's Rule 7 says paper only until the sim gate, backtest or not. The page now says paper only under
Rule 7 and names the CRYPTO-006 stop of its on-disk 15-minute rung. Text check only; nothing runs.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _page():
    with open(os.path.join(ROOT, "forecast.html"), encoding="utf-8") as fh:
        return re.sub(r"\s+", " ", fh.read())


def test_forecast_page_says_paper_only_under_rule_7():
    s = _page()
    assert "no live trade without a proper backtest" not in s
    assert "paper only" in s and "Rule 7" in s and "backtest or not" in s


def test_forecast_page_names_the_crypto006_stop():
    s = _page()
    assert "CRYPTO-006" in s and "2026-10-02" in s
