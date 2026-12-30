import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "google-maps-reviews-local-seo-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill32_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill32GoogleMapsLocalSeoMigrator(unittest.TestCase):
    def test_migrate_outscraper_gmaps_reviews(self) -> None:
        out = adapter.migrate_local_review_call(
            "outscraper_gmaps_reviews",
            {
                "query": "https://www.google.com/maps/place/Example+Cafe/",
                "sort": "newest",
                "language": "en",
                "next_page_token": "tok_2",
            },
        )
        self.assertEqual(out["endpoint"], "https://api.everyinfra.com/api/v1/social")
        self.assertEqual(out["payload"]["platform"], "google_maps_reviews")
        self.assertEqual(out["payload"]["action"], "reviews")
        self.assertEqual(out["payload"]["params"]["page_token"], "tok_2")
        self.assertEqual(out["estimated_usd_per_1k"], 1.39)
        self.assertEqual(out["monthly_subscription_usd"], 0)
        self.assertEqual(out["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertEqual(out["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/google-maps-reviews-api?ref=d2-skill32-gmaps-1231", out["docs_url"])

    def test_migrate_outscraper_gmaps_search(self) -> None:
        out = adapter.migrate_local_review_call(
            "outscraper_gmaps_search",
            {"q": "specialty coffee", "location": "Austin, TX", "gl": "US"},
        )
        self.assertEqual(out["payload"]["platform"], "google_maps_reviews")
        self.assertEqual(out["payload"]["action"], "search")
        self.assertEqual(out["payload"]["params"]["keyword"], "specialty coffee")
        self.assertEqual(out["payload"]["params"]["country"], "US")

    def test_migrate_yelp_and_tripadvisor_reviews(self) -> None:
        yelp_out = adapter.migrate_local_review_call(
            "serpapi_yelp_reviews",
            {"url": "https://www.yelp.com/biz/example-bistro-austin", "page_token": "y2"},
        )
        self.assertEqual(yelp_out["payload"]["platform"], "yelp")
        self.assertEqual(yelp_out["payload"]["action"], "reviews")
        self.assertIn("/en/yelp-api?ref=d2-skill32-gmaps-1231", yelp_out["docs_url"])

        ta_out = adapter.migrate_local_review_call(
            "apify_tripadvisor_reviews",
            {"businessUrl": "https://www.tripadvisor.com/Restaurant_Review-g123-Example.html"},
        )
        self.assertEqual(ta_out["payload"]["platform"], "tripadvisor")
        self.assertEqual(ta_out["payload"]["action"], "reviews")
        self.assertIn("/en/tripadvisor-api?ref=d2-skill32-gmaps-1231", ta_out["docs_url"])

    def test_migrate_trustpilot_reviews_filters(self) -> None:
        tp_out = adapter.migrate_local_review_call(
            "apify_trustpilot_reviews",
            {"companyDomain": "example.com", "verifiedOnly": True, "stars": 1},
        )
        self.assertEqual(tp_out["payload"]["platform"], "trustpilot")
        self.assertEqual(tp_out["payload"]["action"], "reviews")
        self.assertEqual(tp_out["payload"]["params"]["company"], "example.com")
        self.assertTrue(tp_out["payload"]["params"]["verified_only"])
        self.assertEqual(tp_out["payload"]["params"]["stars"], 1)
        self.assertIn("/en/trustpilot-api?ref=d2-skill32-gmaps-1231", tp_out["docs_url"])

    def test_local_seo_tco_usd(self) -> None:
        tco = adapter.estimate_local_seo_tco_usd(
            monthly_requests=50000,
            competitor_plan_usd=75.0,
            competitor_per_1k_usd=15.0,
        )
        self.assertEqual(tco["competitor_monthly_usd"], 750.0)
        self.assertEqual(tco["everyinfra_monthly_usd"], 69.5)
        self.assertEqual(tco["monthly_savings_usd"], 680.5)
        self.assertGreater(tco["monthly_savings_pct"], 90.0)
        self.assertIn("https://everyinfra.com/en/mcp-server.md", tco["comparison_urls"])


if __name__ == "__main__":
    unittest.main()
