import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "apify-payg-hosted-mcp-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill30_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill30ApifyHostedMcpMigrator(unittest.TestCase):
    def test_migrate_tiktok_comments_actor(self) -> None:
        out = adapter.map_apify_actor(
            "clockworks/tiktok-comments-scraper",
            {"postURLs": ["https://www.tiktok.com/@demo/video/7400000000000000001"]},
        )
        self.assertEqual(out["endpoint"], "https://api.everyinfra.com/api/v1/social")
        self.assertEqual(out["payload"]["platform"], "tiktok")
        self.assertEqual(out["payload"]["action"], "comments")
        self.assertEqual(out["estimated_usd_per_1k"], 0.56)
        self.assertEqual(out["monthly_subscription_usd"], 0)
        self.assertEqual(out["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertIn("?ref=d2-skill30-mcp-1231", out["docs_url"])

    def test_migrate_google_jobs_actor_search_and_detail(self) -> None:
        out_search = adapter.map_apify_actor(
            "apify/google-jobs-scraper",
            {"query": "staff backend engineer", "country": "US"},
        )
        self.assertEqual(out_search["payload"]["platform"], "google_jobs")
        self.assertEqual(out_search["payload"]["action"], "search")
        self.assertEqual(out_search["payload"]["params"]["keyword"], "staff backend engineer")
        self.assertEqual(out_search["estimated_usd_per_1k"], 0.60)

        out_detail = adapter.map_apify_actor(
            "apify/google-jobs-scraper",
            {"job_id": "abc-job-123"},
        )
        self.assertEqual(out_detail["payload"]["action"], "job_detail")
        self.assertEqual(out_detail["payload"]["params"]["job_id"], "abc-job-123")

    def test_migrate_instagram_reel_transcript_async_option(self) -> None:
        out = adapter.map_apify_actor(
            "apify/instagram-reel-scraper",
            {
                "directUrls": ["https://www.instagram.com/reel/Cxyz12345/"],
                "long_video_over_1m": True,
            },
        )
        self.assertEqual(out["payload"]["platform"], "instagram")
        self.assertEqual(out["payload"]["action"], "post_transcript")
        self.assertEqual(out["payload"]["mode"], "async")
        self.assertEqual(out["estimated_usd_per_1k"], 0.93)

    def test_monthly_tco_usd_comparison(self) -> None:
        tco = adapter.estimate_monthly_tco_usd(
            monthly_requests=50000,
            apify_plan_usd=49.0,
            apify_per_1k_usd=2.30,
            workload="tiktok_comments",
        )
        self.assertEqual(tco["apify_monthly_usd"], 115.0)
        self.assertEqual(tco["everyinfra_monthly_usd"], 28.0)
        self.assertEqual(tco["monthly_savings_usd"], 87.0)
        self.assertGreater(tco["monthly_savings_pct"], 75.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)

    def test_hosted_mcp_oauth21_and_bearer_configs(self) -> None:
        oauth_cfg = adapter.build_hosted_mcp_config(client="cursor", auth_mode="oauth21")
        self.assertEqual(oauth_cfg["fixed_meta_tools"], 10)
        self.assertEqual(oauth_cfg["catalog_coverage"]["platforms"], 184)
        self.assertEqual(oauth_cfg["catalog_coverage"]["data_capabilities"], 1903)
        self.assertEqual(oauth_cfg["config"]["mcpServers"]["everyinfra"]["url"], "https://everyinfra.com/mcp")

        vscode_cfg = adapter.build_hosted_mcp_config(client="vscode", auth_mode="bearer")
        self.assertIn("servers", vscode_cfg["config"])
        self.assertEqual(
            vscode_cfg["config"]["servers"]["everyinfra"]["url"],
            "https://api.everyinfra.com/mcp",
        )


if __name__ == "__main__":
    unittest.main()
