import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "vc-pe-deal-sourcing-startup-signals-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill41_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill41VcPeDealSourcingMigrator(unittest.TestCase):
    def test_migrate_linkedin_sync_and_async_comments(self) -> None:
        emp = adapter.migrate_vc_signal_call(
            "linkedin", "employees", {"companySlug": "vercel", "location": "San Francisco"}
        )
        self.assertEqual(emp["platform_capabilities_count"], 18)
        self.assertEqual(emp["platform_sync_count"], 17)
        self.assertEqual(emp["execution_mode"], "sync")
        self.assertEqual(emp["estimated_usd_per_1k"], 0.79)
        self.assertIn("/en/linkedin-api?ref=d2-skill41-vcdeal-1231", emp["docs_url"])

        cm = adapter.migrate_vc_signal_call(
            "linkedin", "comments", {"postUrl": "https://www.linkedin.com/posts/example-123"}
        )
        self.assertEqual(cm["execution_mode"], "async")

    def test_migrate_ats_google_jobs_app_stores(self) -> None:
        ats = adapter.migrate_vc_signal_call("ats_jobs", "company_stats", {"companySlug": "linear"})
        self.assertEqual(ats["platform_capabilities_count"], 17)
        self.assertEqual(ats["estimated_usd_per_1k"], 6.00)
        self.assertIn("/en/ats-jobs-api?ref=d2-skill41-vcdeal-1231", ats["docs_url"])

        gj = adapter.migrate_vc_signal_call("google_jobs", "search", {"q": "founding engineer"})
        self.assertEqual(gj["platform_capabilities_count"], 2)
        self.assertEqual(gj["estimated_usd_per_1k"], 0.60)
        self.assertIn("/en/google-jobs-api?ref=d2-skill41-vcdeal-1231", gj["docs_url"])

        ios = adapter.migrate_vc_signal_call("app_store", "reviews", {"trackId": "284882215", "country": "US"})
        self.assertEqual(ios["platform_capabilities_count"], 13)
        self.assertIn("/en/app-store-api?ref=d2-skill41-vcdeal-1231", ios["docs_url"])

        gp = adapter.migrate_vc_signal_call("google_play", "reviews", {"packageName": "com.example.app"})
        self.assertEqual(gp["platform_capabilities_count"], 20)
        self.assertEqual(gp["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertEqual(gp["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertIn("/en/google-play-api?ref=d2-skill41-vcdeal-1231", gp["docs_url"])

    def test_quarterly_50k_vc_tco_usd(self) -> None:
        tco = adapter.estimate_quarterly_50k_vc_tco_usd(
            linkedin_calls=18000,
            ats_calls=2000,
            google_jobs_calls=10000,
            app_store_calls=10000,
            google_play_calls=10000,
            terminal_quarterly_usd=4500.0,
        )
        self.assertEqual(tco["total_endpoints_5in1"], 70)
        self.assertEqual(tco["sync_endpoints"], 69)
        self.assertEqual(tco["async_endpoints"], 1)
        self.assertEqual(tco["quarterly_total_calls"], 50000)
        self.assertEqual(tco["everyinfra_quarterly_usd"], 60.01)
        self.assertEqual(tco["quarterly_savings_usd"], 4439.99)
        self.assertGreater(tco["quarterly_savings_pct"], 98.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill41-vcdeal-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
