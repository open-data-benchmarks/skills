import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "yelp-tripadvisor-trustpilot-gmaps-reputation-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill43_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill43Reputation4In1Migrator(unittest.TestCase):
    def test_migrate_all_four_reputation_platforms(self) -> None:
        yl = adapter.migrate_reputation_call("yelp", "reviews", {"businessUrl": "https://www.yelp.com/biz/example"})
        self.assertEqual(yl["platform_sync_count"], 3)
        self.assertEqual(yl["estimated_usd_per_1k"], 1.39)
        self.assertIn("/en/yelp-api?ref=d2-skill43-rep-1231", yl["docs_url"])

        ta = adapter.migrate_reputation_call("tripadvisor", "restaurants", {"q": "Tokyo ramen"})
        self.assertEqual(ta["platform_sync_count"], 5)
        self.assertIn("/en/tripadvisor-api?ref=d2-skill43-rep-1231", ta["docs_url"])

        tp = adapter.migrate_reputation_call("trustpilot", "reviews", {"companyDomain": "example.com", "verifiedOnly": True, "stars": 1})
        self.assertEqual(tp["platform_sync_count"], 3)
        self.assertTrue(tp["payload"]["params"]["verified_only"])
        self.assertIn("/en/trustpilot-api?ref=d2-skill43-rep-1231", tp["docs_url"])

        gm = adapter.migrate_reputation_call("google_maps_reviews", "business_posts", {"placeUrl": "https://www.google.com/maps/place/Example/"})
        self.assertEqual(gm["platform_sync_count"], 7)
        self.assertEqual(gm["estimated_usd_per_1k"], 0.56)
        self.assertEqual(gm["pricing_md_url"], "https://everyinfra.com/en/pricing.md")
        self.assertEqual(gm["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/google-maps-reviews-api?ref=d2-skill43-rep-1231", gm["docs_url"])

    def test_reputation_4in1_tco_estimate_tagged(self) -> None:
        tco = adapter.estimate_reputation_4in1_tco_usd(
            yelp_calls=10000,
            tripadvisor_calls=10000,
            trustpilot_calls=10000,
            gmaps_calls=20000,
            external_stack_estimate_usd=450.0,
        )
        self.assertEqual(tco["total_endpoints_4in1"], 18)
        self.assertEqual(tco["sync_endpoints"], 18)
        self.assertEqual(tco["async_endpoints"], 0)
        self.assertEqual(tco["external_comparison_basis"], "estimate")
        self.assertEqual(tco["everyinfra_basis"], "verified_live_catalog_rate")
        self.assertEqual(tco["everyinfra_monthly_usd"], 69.45)
        self.assertEqual(tco["monthly_savings_estimate_usd"], 380.55)
        self.assertGreater(tco["monthly_savings_estimate_pct"], 80.0)
        self.assertEqual(tco["billing_guarantee"], "Failed synchronous calls are not charged")


if __name__ == "__main__":
    unittest.main()
