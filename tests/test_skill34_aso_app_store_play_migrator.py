import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "app-store-google-play-aso-reviews-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill34_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill34AsoAppStorePlayMigrator(unittest.TestCase):
    def test_migrate_app_store_reviews_and_top_chart(self) -> None:
        rev = adapter.migrate_aso_call(
            "app_store",
            "reviews",
            {"product_id": "284882215", "country": "US", "sort": "mostRecent"},
        )
        self.assertEqual(rev["payload"]["platform"], "app_store")
        self.assertEqual(rev["payload"]["action"], "reviews")
        self.assertEqual(rev["payload"]["params"]["app_id"], "284882215")
        self.assertEqual(rev["estimated_usd_per_1k"], 1.39)
        self.assertEqual(rev["store_capabilities_count"], 13)
        self.assertIn("/en/app-store-api?ref=d2-skill34-aso-1231", rev["docs_url"])

        chart = adapter.migrate_aso_call(
            "app_store",
            "top_chart",
            {"country": "US", "chart": "topfreeapplications", "limit": 50},
        )
        self.assertEqual(chart["payload"]["action"], "top_chart")
        self.assertEqual(chart["estimated_usd_per_1k"], 3.19)

    def test_migrate_google_play_reviews_and_games(self) -> None:
        rev = adapter.migrate_aso_call(
            "google_play",
            "reviews",
            {"packageName": "com.spotify.music", "gl": "US", "hl": "en"},
        )
        self.assertEqual(rev["payload"]["platform"], "google_play")
        self.assertEqual(rev["payload"]["params"]["app_id"], "com.spotify.music")
        self.assertEqual(rev["payload"]["params"]["country"], "US")
        self.assertEqual(rev["payload"]["params"]["language"], "en")
        self.assertEqual(rev["store_capabilities_count"], 20)
        self.assertIn("/en/google-play-api?ref=d2-skill34-aso-1231", rev["docs_url"])

        games = adapter.migrate_aso_call("google_play", "games", {"country": "US"})
        self.assertEqual(games["estimated_usd_per_1k"], 0.56)

    def test_migrate_aso_keywords_and_bulk_metrics(self) -> None:
        kw = adapter.migrate_aso_call(
            "google_play",
            "keywords_for_app",
            {"appId": "com.duolingo", "country": "US"},
        )
        self.assertEqual(kw["estimated_usd_per_1k"], 11.51)
        self.assertEqual(kw["billing_guarantee"], "Failed synchronous calls are not charged")

        bulk = adapter.migrate_aso_call(
            "app_store",
            "bulk_metrics",
            {"appIds": ["284882215", "389801252"], "country": "US"},
        )
        self.assertEqual(bulk["payload"]["params"]["app_ids"], ["284882215", "389801252"])
        self.assertEqual(bulk["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")

    def test_dual_store_aso_tco_usd(self) -> None:
        tco = adapter.estimate_aso_tco_usd(
            review_calls=20000,
            aso_keyword_calls=500,
            chart_calls=1000,
            saas_monthly_usd=299.0,
        )
        self.assertEqual(tco["dual_store_endpoints"], 33)
        self.assertEqual(tco["everyinfra_monthly_usd"], 36.73)
        self.assertEqual(tco["monthly_savings_usd"], 262.27)
        self.assertGreater(tco["monthly_savings_pct"], 85.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill34-aso-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
