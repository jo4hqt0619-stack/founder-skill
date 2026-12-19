import datetime as dt
import unittest

from _load import load

ss = load("us-stock-desk", "session")


def at(s):
    return ss.status(ss.parse_at(s))


class Session(unittest.TestCase):
    def test_dst_offsets(self):
        self.assertEqual(ss.to_et(dt.datetime(2026, 12, 21, 14, 30))[1], "EST")
        self.assertEqual(ss.to_et(dt.datetime(2027, 7, 6, 14, 30))[1], "EDT")

    def test_week_shape_in_winter(self):
        # Monday 21 Dec 2026, EST = UTC-5
        self.assertEqual(at("2026-12-21T02:00Z")["session"], "overnight")   # Sun 21:00 ET
        self.assertEqual(at("2026-12-21T02:00Z")["trading_date"], "2026-12-21")
        self.assertEqual(at("2026-12-21T01:30Z")["session"], "closed")      # Sun 20:30 ET
        self.assertEqual(at("2026-12-21T10:00Z")["session"], "premarket")   # 05:00 ET
        self.assertEqual(at("2026-12-21T15:00Z")["session"], "regular")     # 10:00 ET
        self.assertEqual(at("2026-12-21T22:00Z")["session"], "afterhours")  # 17:00 ET
        self.assertEqual(at("2026-12-22T01:30Z")["session"], "pause")       # 20:30 ET
        o = at("2026-12-22T02:30Z")                                         # 21:30 ET Mon
        self.assertEqual((o["session"], o["trading_date"]), ("overnight", "2026-12-22"))

    def test_regular_in_summer(self):
        self.assertEqual(at("2027-07-06T13:45Z")["session"], "regular")     # 09:45 EDT
        self.assertEqual(at("2027-07-06T13:15Z")["session"], "premarket")   # 09:15 EDT

    def test_weekend_and_friday_evening(self):
        self.assertEqual(at("2027-01-08T01:30Z")["session"], "pause")       # Thu 20:30 ET
        self.assertEqual(at("2027-01-09T01:30Z")["session"], "closed")      # Fri 20:30 ET
        self.assertEqual(at("2027-01-09T03:00Z")["session"], "closed")      # Fri 22:00 ET
        self.assertEqual(at("2027-01-09T17:00Z")["session"], "closed")      # Saturday

    def test_holidays_and_early_close(self):
        self.assertEqual(at("2026-12-25T15:00Z")["session"], "closed")      # Christmas
        self.assertEqual(at("2026-12-25T03:00Z")["session"], "closed")      # Thu 22:00 ET, eve of holiday
        self.assertEqual(at("2026-12-26T03:00Z")["session"], "closed")      # Fri night
        self.assertEqual(at("2026-12-24T18:30Z")["session"], "afterhours")  # 13:30 ET, early close
        self.assertEqual(at("2026-12-24T17:30Z")["session"], "regular")     # 12:30 ET

    def test_boundaries(self):
        s = at("2026-12-21T15:00Z")                                         # Mon 10:00 ET
        self.assertEqual(s["session_started_et"], "2026-12-21 09:30")
        self.assertEqual(s["minutes_into_session"], 30)
        self.assertEqual((s["next_change_et"], s["next_session"]), ("2026-12-21 16:00", "afterhours"))
        f = at("2027-01-08T23:00Z")                                         # Fri 18:00 ET
        self.assertEqual((f["next_change_et"], f["next_session"]), ("2027-01-08 20:00", "closed"))

    def test_exit_code(self):
        self.assertEqual(ss.main(["--at", "2026-12-21T15:00Z"]), 0)
        self.assertEqual(ss.main(["--at", "2026-12-26T15:00Z"]), 3)


if __name__ == "__main__":
    unittest.main()
