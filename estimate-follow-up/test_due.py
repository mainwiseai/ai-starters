"""Checks the "which quotes are due" rules. No API key needed.  Run:  pytest"""

from datetime import date

from draft_followups import is_due

TODAY = date(2026, 12, 6)


def quote(sent, last="", status="open"):
    return {"sent_date": sent, "last_contact": last, "status": status}


def test_new_quote_waits_for_first_follow_up():
    assert not is_due(quote("2026-12-04"), TODAY, first_after=3, gap=7)
    assert is_due(quote("2026-12-03"), TODAY, first_after=3, gap=7)


def test_recent_contact_blocks_another_follow_up():
    assert not is_due(quote("2026-11-15", last="2026-12-03"), TODAY, first_after=3, gap=7)
    assert is_due(quote("2026-10-30", last="2026-11-10"), TODAY, first_after=3, gap=7)


def test_closed_quotes_are_skipped():
    assert not is_due(quote("2026-11-01", status="won"), TODAY, first_after=3, gap=7)
    assert not is_due(quote("2026-11-01", status="Lost"), TODAY, first_after=3, gap=7)
