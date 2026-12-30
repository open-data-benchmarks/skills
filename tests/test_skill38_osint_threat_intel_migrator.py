import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "telegram-reddit-x-news-osint-threat-intel-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill38_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill38OsintThreatIntelMigrator(unittest.TestCase):
    def test_migrate_telegram_channel_and_search(self) -> None:
        ch = adapter.migrate_osint_call("telegram", "channel_posts", {"channel": "@threatfeed"})
        self.assertEqual(ch["payload"]["platform"], "telegram")
        self.assertEqual(ch["payload"]["params"]["username"], "threatfeed")
        self.assertEqual(ch["estimated_usd_per_1k"], 0.56)
        self.assertEqual(ch["platform_capabilities_count"], 10)
        self.assertIn("/en/telegram-api?ref=d2-skill38-osint-1231", ch["docs_url"])

        sr = adapter.migrate_osint_call("telegram", "search", {"q": "CVE-2026-99999", "since": "2026-12-01"})
        self.assertEqual(sr["payload"]["params"]["keyword"], "CVE-2026-99999")
        self.assertEqual(sr["payload"]["params"]["since"], "2026-12-01")

    def test_migrate_reddit_and_twitter_osint(self) -> None:
        rd = adapter.migrate_osint_call(
            "reddit", "subreddit_posts", {"sub": "netsec", "sort": "new", "include_post_text": True}
        )
        self.assertEqual(rd["payload"]["platform"], "reddit")
        self.assertEqual(rd["payload"]["params"]["subreddit"], "netsec")
        self.assertEqual(rd["platform_capabilities_count"], 26)
        self.assertIn("/en/reddit-api?ref=d2-skill38-osint-1231", rd["docs_url"])

        tw = adapter.migrate_osint_call("twitter", "search", {"q": "ransomware breach", "sort": "latest"})
        self.assertEqual(tw["payload"]["platform"], "twitter")
        self.assertEqual(tw["estimated_usd_per_1k"], 0.79)
        self.assertEqual(tw["platform_capabilities_count"], 39)
        self.assertIn("/en/twitter-api?ref=d2-skill38-osint-1231", tw["docs_url"])

    def test_migrate_google_news_search(self) -> None:
        gn = adapter.migrate_osint_call(
            "google_news", "search", {"q": "zero-day vulnerability", "gl": "US", "time_window": "24h"}
        )
        self.assertEqual(gn["payload"]["platform"], "google_news")
        self.assertEqual(gn["payload"]["params"]["country"], "US")
        self.assertEqual(gn["estimated_usd_per_1k"], 0.79)
        self.assertEqual(gn["platform_capabilities_count"], 13)
        self.assertEqual(gn["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertEqual(gn["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/google-news-api?ref=d2-skill38-osint-1231", gn["docs_url"])

    def test_osint_tco_usd(self) -> None:
        tco = adapter.estimate_osint_tco_usd(
            telegram_calls=20000,
            reddit_calls=20000,
            twitter_calls=25000,
            news_calls=15000,
            saas_monthly_usd=599.0,
        )
        self.assertEqual(tco["total_endpoints_4platform"], 88)
        self.assertEqual(tco["total_monthly_calls"], 80000)
        self.assertEqual(tco["everyinfra_monthly_usd"], 58.64)
        self.assertEqual(tco["monthly_savings_usd"], 540.36)
        self.assertGreater(tco["monthly_savings_pct"], 90.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill38-osint-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
