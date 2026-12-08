"""Tests for the weekly event updater and its parsers.

Run: pytest
"""
import sqlite3

import pytest

from scripts.collector import update_db
from scripts.collector.build_db import load_fight_details, load_fighter, open_db
from scripts.collector.scrape_ufcstats import (
    BASE,
    fetch,
    parse_event_listing,
    parse_event_page,
    parse_fight_details,
    parse_fighter_profile,
)

LISTING_HTML = """
<table><tbody>
<tr class="b-statistics__table-row"><td></td></tr>
<tr class="b-statistics__table-row">
  <td class="b-statistics__table-col"><i>
    <a class="b-link" href="http://ufcstats.com/event-details/aaaa111122223333">UFC 999: Test vs. Rival</a>
    <span class="b-statistics__date">July 18, 2026</span>
  </i></td>
  <td class="b-statistics__table-col">Las Vegas, Nevada, USA</td>
</tr>
</tbody></table>
"""

EVENT_PAGE_HTML = """
<h2 class="b-content__title"><span class="b-content__title-highlight">UFC 999: Test vs. Rival</span></h2>
<ul>
  <li class="b-list__box-list-item">Date: July 18, 2026</li>
  <li class="b-list__box-list-item">Location: Las Vegas, Nevada, USA</li>
</ul>
<table><tbody>
<tr class="b-fight-details__table-row" data-link="http://ufcstats.com/fight-details/bbbbbbbbbbbbbbb9">
  <td><a href="http://ufcstats.com/fighter-details/aaaaaaaaaaaaaaaa">Test Fighter</a>
      <a href="http://ufcstats.com/fighter-details/dddddddddddddddd">New Guy</a></td>
</tr>
</tbody></table>
"""


def test_parse_event_listing():
    events = parse_event_listing(LISTING_HTML)
    assert events == [
        {
            "id": "aaaa111122223333",
            "url": "http://ufcstats.com/event-details/aaaa111122223333",
            "name": "UFC 999: Test vs. Rival",
            "date": "July 18, 2026",
            "location": "Las Vegas, Nevada, USA",
        }
    ]


def test_parse_event_listing_resolves_relative_url():
    html = LISTING_HTML.replace(
        "http://ufcstats.com/event-details/aaaa111122223333",
        "/event-details/a1bf037613180253",
    )
    events = parse_event_listing(html)
    assert events[0]["id"] == "a1bf037613180253"
    assert events[0]["url"] == f"{BASE}/event-details/a1bf037613180253"


def test_parse_event_page():
    page = parse_event_page(
        EVENT_PAGE_HTML, url="http://ufcstats.com/event-details/aaaa111122223333"
    )
    assert page["id"] == "aaaa111122223333"
    assert page["name"] == "UFC 999: Test vs. Rival"
    assert page["location"] == "Las Vegas, Nevada, USA"
    assert page["bouts"] == [
        {
            "fight_id": "bbbbbbbbbbbbbbb9",
            "fight_url": "http://ufcstats.com/fight-details/bbbbbbbbbbbbbbb9",
            "fighters": [
                {"id": "aaaaaaaaaaaaaaaa", "name": "Test Fighter"},
                {"id": "dddddddddddddddd", "name": "New Guy"},
            ],
        }
    ]


def test_parse_relative_fight_and_profile_urls():
    rel_event_html = (
        EVENT_PAGE_HTML
        .replace("http://ufcstats.com/fight-details/", "/fight-details/")
        .replace("http://ufcstats.com/fighter-details/", "/fighter-details/")
    )
    page = parse_event_page(rel_event_html, url="/event-details/a1bf037613180253")
    assert page["id"] == "a1bf037613180253"
    assert page["url"] == f"{BASE}/event-details/a1bf037613180253"
    assert page["bouts"][0]["fight_url"] == f"{BASE}/fight-details/bbbbbbbbbbbbbbb9"
    assert page["bouts"][0]["fighters"] == [
        {"id": "aaaaaaaaaaaaaaaa", "name": "Test Fighter"},
        {"id": "dddddddddddddddd", "name": "New Guy"},
    ]

    profile_html = """
    <span class="b-content__title-highlight">Test Fighter</span>
    <span class="b-content__title-record">Record: 1-0-0</span>
    <table><tbody>
    <tr class="b-fight-details__table-row" data-link="/fight-details/bbbbbbbbbbbbbbb9">
      <td class="b-fight-details__table-col"><p>win</p></td>
      <td class="b-fight-details__table-col"><p>Test Fighter</p><p>New Guy</p></td>
      <td class="b-fight-details__table-col"><p>1</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>5</p><p>2</p></td>
      <td class="b-fight-details__table-col"><p>0</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>0</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>UFC 999</p><p>Jul. 18, 2026</p></td>
      <td class="b-fight-details__table-col"><p>KO/TKO</p><p>Punch</p></td>
      <td class="b-fight-details__table-col"><p>1</p></td>
      <td class="b-fight-details__table-col"><p>1:00</p></td>
    </tr>
    </tbody></table>
    """
    profile = parse_fighter_profile(profile_html, url="/fighter-details/aaaaaaaaaaaaaaaa")
    assert profile["id"] == "aaaaaaaaaaaaaaaa"
    assert profile["url"] == f"{BASE}/fighter-details/aaaaaaaaaaaaaaaa"
    assert profile["fights"][0]["fight_url"] == f"{BASE}/fight-details/bbbbbbbbbbbbbbb9"


def test_fetch_resolves_relative_url():
    seen: list[tuple[str, dict]] = []

    class DummyResponse:
        text = "<html>ok</html>"

        def raise_for_status(self):
            return None

    class DummySession:
        def get(self, url, **kwargs):
            seen.append((url, kwargs))
            return DummyResponse()

    body = fetch(DummySession(), "/event-details/a1bf037613180253")
    assert body == "<html>ok</html>"
    assert len(seen) == 1
    expected_url = f"{BASE}/event-details/a1bf037613180253"
    assert seen[0][0] == expected_url
    assert seen[0][1]["headers"]["Referer"] == expected_url


def test_norm_date():
    assert update_db._norm_date("July 18, 2026") == "Jul. 18, 2026"
    assert update_db._norm_date("Jul. 18, 2026") == "Jul. 18, 2026"  # already normal


def test_migration_adds_event_columns(tmp_path):
    path = tmp_path / "legacy.db"
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE events (id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT UNIQUE NOT NULL, date TEXT)"
    )
    conn.execute("INSERT INTO events (name, date) VALUES ('Old Event', 'Jan. 01, 2020')")
    conn.commit()
    conn.close()

    conn = open_db(str(path))
    cols = {row[1] for row in conn.execute("PRAGMA table_info(events)")}
    assert {"ufcstats_id", "location", "url", "status"} <= cols
    row = conn.execute("SELECT * FROM events WHERE name = 'Old Event'").fetchone()
    assert row["status"] is None
    conn.close()


PROFILE = {
    "type": "fighter",
    "id": "aaaaaaaaaaaaaaaa",
    "url": "http://ufcstats.com/fighter-details/aaaaaaaaaaaaaaaa",
    "name": "Test Fighter",
    "wins": 1, "losses": 0, "draws": 0,
    "fights": [
        {
            "fight_url": "http://ufcstats.com/fight-details/bbbbbbbbbbbbbbb9",
            "result": "win", "opponent": "New Guy",
            "event": "UFC 999: Test vs. Rival", "date": "Jul. 18, 2026",
            "method": "KO/TKO", "method_detail": "", "round": "1", "time": "1:00",
            "kd": "1", "sig_str": "5", "td": "0", "sub_att": "0",
        }
    ],
}

DETAILS = {
    "type": "fight_details",
    "id": "bbbbbbbbbbbbbbb9",
    "event": "UFC 999: Test vs. Rival",
    "bout_type": "Lightweight Bout",
    "method": "KO/TKO", "end_round": 1, "end_time": "1:00",
    "fighters": [], "round_stats": [],
}

LISTED = {
    "id": "aaaa111122223333",
    "url": "http://ufcstats.com/event-details/aaaa111122223333",
    "name": "UFC 999: Test vs. Rival",
    "date": "July 18, 2026",
    "location": "Las Vegas, Nevada, USA",
}


def test_reconcile_marks_locally_complete_event(tmp_path, monkeypatch):
    conn = open_db(str(tmp_path / "ufc.db"))
    with conn:
        load_fighter(conn, PROFILE)
        load_fight_details(conn, DETAILS)

    def no_network(*args, **kwargs):
        raise AssertionError("network should not be touched")

    monkeypatch.setattr(update_db.scraper, "scrape_event", no_network)
    summary = update_db.reconcile(conn, session=None, listed_events=[LISTED], delay=0)
    assert summary["marked"] == 1 and summary["ingested"] == 0

    row = conn.execute("SELECT * FROM events WHERE name = ?", (LISTED["name"],)).fetchone()
    assert row["status"] == "completed"
    assert row["location"] == "Las Vegas, Nevada, USA"
    assert row["ufcstats_id"] == LISTED["id"]

    # Second run: skipped outright as already current.
    summary = update_db.reconcile(conn, session=None, listed_events=[LISTED], delay=0)
    assert summary["already_current"] == 1 and summary["marked"] == 0
    conn.close()


def test_reconcile_ingests_new_event(tmp_path, monkeypatch):
    conn = open_db(str(tmp_path / "ufc.db"))
    scraped: dict[str, list] = {"fighters": [], "fights": []}

    event_page = parse_event_page(
        EVENT_PAGE_HTML, url="http://ufcstats.com/event-details/aaaa111122223333"
    )
    monkeypatch.setattr(update_db.scraper, "scrape_event", lambda s, url: event_page)

    def fake_fighter(session, url):
        fid = url.rsplit("/", 1)[1]
        scraped["fighters"].append(fid)
        return {**PROFILE, "id": fid, "url": url,
                "name": "Test Fighter" if fid.startswith("a") else "New Guy"}

    def fake_fight(session, url):
        scraped["fights"].append(url.rsplit("/", 1)[1])
        return DETAILS

    monkeypatch.setattr(update_db.scraper, "scrape_fighter", fake_fighter)
    monkeypatch.setattr(update_db.scraper, "scrape_fight", fake_fight)

    summary = update_db.reconcile(conn, session=None, listed_events=[LISTED], delay=0)
    assert summary["ingested"] == 1
    assert sorted(scraped["fighters"]) == ["aaaaaaaaaaaaaaaa", "dddddddddddddddd"]
    assert scraped["fights"] == ["bbbbbbbbbbbbbbb9"]

    row = conn.execute("SELECT * FROM events WHERE name = ?", (LISTED["name"],)).fetchone()
    assert row["status"] == "completed"
    assert conn.execute("SELECT COUNT(*) FROM fight_details").fetchone()[0] == 1
    conn.close()

def test_cli_failed_event_returns_failure(tmp_path, monkeypatch):
    monkeypatch.setattr(update_db.scraper, "make_session", lambda: None)
    monkeypatch.setattr(update_db.scraper, "list_completed_events", lambda session: [LISTED])
    def fail(*args):
        raise RuntimeError("simulated source failure")
    monkeypatch.setattr(update_db.scraper, "scrape_event", fail)
    assert update_db.main(["--db", str(tmp_path / "failed.db"), "--delay", "0"]) == 1


def test_new_history_pairing_fetches_real_missing_opponent(tmp_path, monkeypatch):
    import copy
    conn = open_db(str(tmp_path / "repair.db"))
    with conn:
        load_fighter(conn, PROFILE)
    details = copy.deepcopy(DETAILS)
    details["fighters"] = [{"id":"aaaaaaaaaaaaaaaa"}, {"id":"dddddddddddddddd"}]
    opponent = copy.deepcopy(PROFILE)
    opponent["id"] = "dddddddddddddddd"
    opponent["fights"][0]["result"] = "loss"
    monkeypatch.setattr(update_db.scraper,"scrape_fight",lambda *args:details)
    monkeypatch.setattr(update_db.scraper,"scrape_fighter",lambda *args:opponent)
    result = update_db.repair_perspectives(conn,None,delay=0)
    assert result == {"fights":1,"profiles":1,"requests":2}
    assert conn.execute("SELECT COUNT(*) FROM fights").fetchone()[0] == 2
    assert update_db.repair_perspectives(conn,None,delay=0)["requests"] == 0
    conn.close()


def test_history_pairing_stops_on_budget_or_wrong_source_identity(tmp_path,monkeypatch):
    import copy
    conn = open_db(str(tmp_path / "repair.db"))
    with conn:
        load_fighter(conn, PROFILE)
    details=copy.deepcopy(DETAILS)
    details["fighters"]=[{"id":"aaaaaaaaaaaaaaaa"},{"id":"dddddddddddddddd"}]
    monkeypatch.setattr(update_db.scraper,"scrape_fight",lambda *args:details)
    with pytest.raises(RuntimeError,match="limit"):
        update_db.repair_perspectives(conn,None,delay=0,max_requests=1)
    details["id"]="bad"
    with pytest.raises(RuntimeError,match="identity mismatch"):
        update_db.repair_perspectives(conn,None,delay=0)
    conn.close()


def test_parse_data_href_and_anchor_fallback():
    event_html = """
    <h2 class="b-content__title"><span class="b-content__title-highlight">UFC Fight Night</span></h2>
    <ul>
      <li class="b-list__box-list-item">Date: December 05, 2026</li>
      <li class="b-list__box-list-item">Location: Las Vegas, Nevada, USA</li>
    </ul>
    <table><tbody>
    <tr class="b-fight-details__table-row b-fight-details__table-row__hover row-clickable" data-href="/fight-details/87d213d3fe0bfe05">
      <td><a href="/fighter-details/aaaaaaaaaaaaaaaa">Fighter A</a>
          <a href="/fighter-details/dddddddddddddddd">Fighter B</a></td>
    </tr>
    <tr class="b-fight-details__table-row">
      <td><a href="/fight-details/1111222233334444">win</a>
          <a href="/fighter-details/bbbbbbbbbbbbbbbb">Fighter C</a>
          <a href="/fighter-details/cccccccccccccccc">Fighter D</a></td>
    </tr>
    </tbody></table>
    """
    page = parse_event_page(event_html, url="/event-details/a1bf037613180253")
    assert [b["fight_id"] for b in page["bouts"]] == [
        "87d213d3fe0bfe05",
        "1111222233334444",
    ]
    assert [b["fight_url"] for b in page["bouts"]] == [
        f"{BASE}/fight-details/87d213d3fe0bfe05",
        f"{BASE}/fight-details/1111222233334444",
    ]

    profile_html = """
    <span class="b-content__title-highlight">Fighter A</span>
    <span class="b-content__title-record">Record: 1-0-0</span>
    <table><tbody>
    <tr class="b-fight-details__table-row" data-href="/fight-details/9999999999999999">
      <td class="b-fight-details__table-col"><p>next</p></td>
      <td class="b-fight-details__table-col"><p>Fighter A</p><p>Future Opp</p></td>
      <td class="b-fight-details__table-col"><p>--</p><p>--</p></td>
      <td class="b-fight-details__table-col"><p>--</p><p>--</p></td>
      <td class="b-fight-details__table-col"><p>--</p><p>--</p></td>
      <td class="b-fight-details__table-col"><p>--</p><p>--</p></td>
      <td class="b-fight-details__table-col"><p>UFC Next</p><p>Jan. 01, 2027</p></td>
      <td class="b-fight-details__table-col"><p></p><p></p></td>
      <td class="b-fight-details__table-col"><p></p></td>
      <td class="b-fight-details__table-col"><p></p></td>
    </tr>
    <tr class="b-fight-details__table-row row-clickable" data-href="/fight-details/87d213d3fe0bfe05">
      <td class="b-fight-details__table-col"><p>Loss</p></td>
      <td class="b-fight-details__table-col"><p>Fighter A</p><p>Fighter B</p></td>
      <td class="b-fight-details__table-col"><p>1</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>12</p><p>4</p></td>
      <td class="b-fight-details__table-col"><p>0</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>0</p><p>0</p></td>
      <td class="b-fight-details__table-col"><p>UFC Fight Night</p><p>Dec. 05, 2026</p></td>
      <td class="b-fight-details__table-col"><p>KO/TKO</p><p>Punch</p></td>
      <td class="b-fight-details__table-col"><p>2</p></td>
      <td class="b-fight-details__table-col"><p>3:15</p></td>
    </tr>
    </tbody></table>
    """
    profile = parse_fighter_profile(profile_html, url="/fighter-details/aaaaaaaaaaaaaaaa")
    assert len(profile["fights"]) == 1
    assert profile["fights"][0]["fight_url"] == f"{BASE}/fight-details/87d213d3fe0bfe05"
    assert profile["fights"][0]["result"] == "loss"


def test_reconcile_rejects_empty_event_and_recovers_empty_completed_event(tmp_path, monkeypatch):
    conn = open_db(str(tmp_path / "ufc.db"))
    empty_page = {**LISTED, "bouts": []}
    monkeypatch.setattr(update_db.scraper, "scrape_event", lambda s, url: empty_page)

    summary = update_db.reconcile(conn, session=None, listed_events=[LISTED], delay=0)
    assert summary["ingested"] == 0
    assert len(summary["failures"]) == 1
    assert conn.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 0

    # Simulate an existing DB where a prior broken run marked the event completed with 0 fights.
    with conn:
        update_db._mark_completed(conn, LISTED)
    assert conn.execute("SELECT status FROM events WHERE name = ?", (LISTED["name"],)).fetchone()[0] == "completed"

    event_page = parse_event_page(
        EVENT_PAGE_HTML, url="http://ufcstats.com/event-details/aaaa111122223333"
    )
    monkeypatch.setattr(update_db.scraper, "scrape_event", lambda s, url: event_page)
    monkeypatch.setattr(
        update_db.scraper,
        "scrape_fighter",
        lambda s, url: {
            **PROFILE,
            "id": url.rsplit("/", 1)[1],
            "url": url,
        },
    )
    monkeypatch.setattr(update_db.scraper, "scrape_fight", lambda s, url: DETAILS)

    summary = update_db.reconcile(conn, session=None, listed_events=[LISTED], delay=0)
    assert summary["already_current"] == 0
    assert summary["ingested"] == 1
    assert summary["failures"] == []
    assert conn.execute("SELECT COUNT(*) FROM fights").fetchone()[0] == 2
    conn.close()


def test_ingest_event_rejects_profiles_with_no_matching_fights(tmp_path, monkeypatch):
    conn = open_db(str(tmp_path / "ufc.db"))
    event_page = parse_event_page(
        EVENT_PAGE_HTML, url="http://ufcstats.com/event-details/aaaa111122223333"
    )
    monkeypatch.setattr(update_db.scraper, "scrape_event", lambda s, url: event_page)
    monkeypatch.setattr(
        update_db.scraper,
        "scrape_fighter",
        lambda s, url: {**PROFILE, "id": url.rsplit("/", 1)[1], "url": url, "fights": []},
    )
    with pytest.raises(RuntimeError, match="No fight rows were ingested"):
        update_db.ingest_event(conn, session=None, listed=LISTED, delay=0)
    assert conn.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 0
    conn.close()


def test_parse_fight_details_handles_tbody_round_headers():
    html = """
    <h2 class="b-content__title"><a href="/event-details/a1bf037613180253">UFC Fight Night: Adesanya vs. Kopylov</a></h2>
    <div class="b-fight-details__person">
      <i class="b-fight-details__person-status">W</i>
      <a class="b-fight-details__person-link" href="/fighter-details/1338e2c7480bdf9e">Israel Adesanya</a>
    </div>
    <div class="b-fight-details__person">
      <i class="b-fight-details__person-status">L</i>
      <a class="b-fight-details__person-link" href="/fighter-details/9d83f6da776ff7d6">Roman Kopylov</a>
    </div>
    <i class="b-fight-details__fight-title">Middleweight Bout</i>
    <i class="b-fight-details__text-item_first"><i class="b-fight-details__label">Method:</i> Decision - Unanimous</i>
    <i class="b-fight-details__text-item"><i class="b-fight-details__label">Round:</i> 5</i>
    <i class="b-fight-details__text-item"><i class="b-fight-details__label">Time:</i> 5:00</i>
    <table>
      <thead><tr>
        <th>Fighter</th><th>KD</th><th>Sig. str.</th><th>Sig. str. %</th>
        <th>Total str.</th><th>Td</th><th>Td %</th><th>Sub. att</th><th>Rev.</th><th>Ctrl</th>
      </tr></thead>
      <tbody>
        <tr>
          <td><p><a href="/fighter-details/1338e2c7480bdf9e">Israel Adesanya</a></p><p><a href="/fighter-details/9d83f6da776ff7d6">Roman Kopylov</a></p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>114 of 202</p><p>76 of 159</p></td>
          <td><p>56%</p><p>47%</p></td>
          <td><p>120 of 210</p><p>89 of 176</p></td>
          <td><p>0 of 0</p><p>5 of 6</p></td>
          <td><p>---</p><p>83%</p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>0:00</p><p>1:52</p></td>
        </tr>
      </tbody>
    </table>
    <table>
      <thead><tr>
        <th>Fighter</th><th>KD</th><th>Sig. str.</th><th>Sig. str. %</th>
        <th>Total str.</th><th>Td</th><th>Td %</th><th>Sub. att</th><th>Rev.</th><th>Ctrl</th>
      </tr></thead>
      <tbody>
        <tr><th colspan="10">Round 1</th></tr>
        <tr>
          <td><p>Israel Adesanya</p><p>Roman Kopylov</p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>20 of 40</p><p>15 of 30</p></td>
          <td><p>50%</p><p>50%</p></td>
          <td><p>22 of 42</p><p>18 of 34</p></td>
          <td><p>0 of 0</p><p>1 of 1</p></td>
          <td><p>---</p><p>100%</p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>0</p><p>0</p></td>
          <td><p>0:00</p><p>0:30</p></td>
        </tr>
      </tbody>
    </table>
    <table>
      <thead><tr>
        <th>Fighter</th><th>Sig. str</th><th>Sig. str. %</th>
        <th>Head</th><th>Body</th><th>Leg</th><th>Distance</th><th>Clinch</th><th>Ground</th>
      </tr></thead>
      <tbody>
        <tr>
          <td><p>Israel Adesanya</p><p>Roman Kopylov</p></td>
          <td><p>114 of 202</p><p>76 of 159</p></td>
          <td><p>56%</p><p>47%</p></td>
          <td><p>40 of 110</p><p>47 of 113</p></td>
          <td><p>31 of 41</p><p>23 of 37</p></td>
          <td><p>43 of 51</p><p>6 of 9</p></td>
          <td><p>111 of 199</p><p>64 of 144</p></td>
          <td><p>3 of 3</p><p>7 of 8</p></td>
          <td><p>0 of 0</p><p>5 of 7</p></td>
        </tr>
      </tbody>
    </table>
    <table>
      <thead><tr>
        <th>Fighter</th><th>Sig. str</th><th>Sig. str. %</th>
        <th>Head</th><th>Body</th><th>Leg</th><th>Distance</th><th>Clinch</th><th>Ground</th>
      </tr></thead>
      <tbody>
        <tr><td colspan="9">Round 1</td></tr>
        <tr>
          <td><p>Israel Adesanya</p><p>Roman Kopylov</p></td>
          <td><p>20 of 40</p><p>15 of 30</p></td>
          <td><p>50%</p><p>50%</p></td>
          <td><p>10 of 20</p><p>8 of 16</p></td>
          <td><p>5 of 10</p><p>4 of 8</p></td>
          <td><p>5 of 10</p><p>3 of 6</p></td>
          <td><p>19 of 38</p><p>12 of 25</p></td>
          <td><p>1 of 2</p><p>2 of 3</p></td>
          <td><p>0 of 0</p><p>1 of 2</p></td>
        </tr>
      </tbody>
    </table>
    """
    parsed = parse_fight_details(html, url="/fight-details/87d213d3fe0bfe05")
    assert parsed["id"] == "87d213d3fe0bfe05"
    assert parsed["url"] == f"{BASE}/fight-details/87d213d3fe0bfe05"
    by_key = {(r["fighter_id"], r["round"]): r for r in parsed["round_stats"]}
    assert by_key[("1338e2c7480bdf9e", 0)]["sig_landed"] == 114
    assert by_key[("1338e2c7480bdf9e", 0)]["head_landed"] == 40
    assert by_key[("9d83f6da776ff7d6", 0)]["ctrl_seconds"] == 112
    assert by_key[("1338e2c7480bdf9e", 1)]["sig_landed"] == 20
    assert by_key[("9d83f6da776ff7d6", 1)]["ground_landed"] == 1
