import reports
from reports import DemoWatch

T = ["AAPL", "JPM", "PFE"]


def test_all_reports_run_in_demo():
    for k, f in reports.REPORTS.items():
        assert len(f(T, DemoWatch())) > 50, k


def test_earnings_this_week_and_history():
    txt = reports.report_earnings(T, DemoWatch())
    assert "What it needs to announce" in txt or "No watchlist companies" in txt
    assert len(reports.earnings_history(DemoWatch(), "AAPL")) == 12


def test_picks_ranked_by_risk():
    txt = reports.report_picks(T, DemoWatch())
    assert "MOST to LEAST risky" in txt and txt.count("**") >= 6


def test_insider_summary():
    buy, sell, _ = reports.insider_summary(DemoWatch().insiders("AAPL"))
    assert buy >= 0 and sell >= 0


def _m(t, m1, m6, y1, vol, dd, vs_ma, sur=0.0):
    return {"t": t, "m1": m1, "m6": m6, "y1": y1, "vol": vol, "dd": dd, "vs_ma": vs_ma,
            "sur": sur, "net_ins": 0, "price": 100.0}


def test_moonshot_does_not_win_every_horizon():
    # Dec 2026 bug: MRNA (+818%/yr, 194% vol) was picked for short, mid AND long term.
    ms = [_m("MRNA", 0.076, 4.226, 8.181, 1.94, -0.342, 1.603, 46.5),
          _m("MSFT", 0.02, 0.10, 0.18, 0.22, -0.12, 0.08, 4.0),
          _m("JNJ", 0.01, 0.06, 0.12, 0.15, -0.08, 0.05, 3.0),
          _m("NVDA", 0.12, 0.40, 0.90, 0.50, -0.25, 0.35, 8.0),
          _m("KO", 0.00, 0.03, 0.08, 0.13, -0.07, 0.03, 2.0),
          _m("PLTR", 0.15, 0.80, 1.50, 0.70, -0.30, 0.50, 10.0)]
    picks = {h: m["t"] for _, h, m in reports.choose_picks(ms)}
    assert len(set(picks.values())) == 3, picks
    assert picks["Long term (3+ years)"] in {"MSFT", "JNJ", "KO"}, picks
    risks = [r for r, _, _ in reports.choose_picks(ms)]
    assert len(risks) == 3


def test_picks_distinct_in_demo():
    import re
    txt = reports.report_picks(T, DemoWatch())
    names = re.findall(r"\*\*[^:]+: ([^*]+)\*\*", txt)
    assert len(names) == 3 and len(set(names)) == 3, names
