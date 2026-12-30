import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "playwright-puppeteer-scrapy-to-rest-mcp-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill42_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill42PlaywrightPuppeteerScrapyMigrator(unittest.TestCase):
    def test_migrate_playwright_read_and_puppeteer_web(self) -> None:
        pw = adapter.migrate_browser_job("playwright", "read", "https://example.com/pricing")
        self.assertEqual(pw["endpoint"], "https://api.everyinfra.com/api/v1/search")
        self.assertEqual(pw["payload"], {"tool": "read", "url": "https://example.com/pricing"})
        self.assertEqual(pw["estimated_usd_per_1k"], 0.69)
        self.assertEqual(pw["monthly_subscription_usd"], 0)
        self.assertEqual(pw["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertIn("/en/web-reader-api?ref=d2-skill42-browser-1231", pw["docs_url"])
        self.assertEqual(pw["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")

        pp = adapter.migrate_browser_job("puppeteer", "web", "best structured data api 2027")
        self.assertEqual(pp["payload"], {"tool": "web", "query": "best structured data api 2027"})
        self.assertIn("/en/search/web?ref=d2-skill42-browser-1231", pp["docs_url"])
        self.assertIn("/en/alternatives/google-custom-search?ref=d2-skill42-browser-1231", pp["cse_migration_url"])

    def test_migrate_scrapy_crawl_and_map(self) -> None:
        cr = adapter.migrate_browser_job("scrapy", "crawl", "https://docs.example.com")
        self.assertEqual(cr["payload"]["tool"], "crawl")
        mp = adapter.migrate_browser_job("scrapy", "map", "https://docs.example.com")
        self.assertEqual(mp["payload"]["tool"], "map")

    def test_self_hosted_tco_explicitly_labeled_estimate(self) -> None:
        tco = adapter.estimate_self_hosted_vs_managed_tco_usd(
            monthly_pages=100000,
            container_compute_estimate_usd=180.0,
            residential_proxy_estimate_usd=240.0,
            maintenance_ops_estimate_usd=400.0,
        )
        self.assertEqual(tco["self_hosted_basis"], "estimate")
        self.assertEqual(tco["everyinfra_basis"], "verified_live_catalog_rate")
        self.assertEqual(tco["self_hosted_monthly_total_estimate_usd"], 820.0)
        self.assertEqual(tco["everyinfra_monthly_usd"], 69.4)
        self.assertEqual(tco["monthly_savings_estimate_usd"], 750.6)
        self.assertGreater(tco["monthly_savings_estimate_pct"], 90.0)
        self.assertIn("/en/pricing?ref=d2-skill42-browser-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
