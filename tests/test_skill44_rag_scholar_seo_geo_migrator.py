import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "ai-rag-scholar-crosscheck-seo-geo-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill44_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill44RagScholarSeoGeoMigrator(unittest.TestCase):
    def test_rag_scholar_and_crosscheck_calls(self) -> None:
        sc = adapter.build_rag_search_call("scholar", "retrieval augmented generation hallucination mitigation")
        self.assertEqual(sc["ai_search_tools_total"], 17)
        self.assertEqual(sc["estimated_usd_per_1k"], 0.69)
        self.assertEqual(sc["payload"]["tool"], "scholar")
        self.assertIn("/en/search/web?ref=d2-skill44-raggeo-1231", sc["docs_url"])

        cc = adapter.build_rag_search_call("crosscheck", "Google Custom Search JSON API sunset date 2027")
        self.assertEqual(cc["estimated_usd_per_1k"], 2.78)
        self.assertEqual(cc["billing_guarantee"], "Failed synchronous calls are not charged")

        rd = adapter.build_rag_search_call("read", "https://everyinfra.com/en/mcp-server.md")
        self.assertEqual(rd["payload"]["url"], "https://everyinfra.com/en/mcp-server.md")

    def test_seo_geo_sync_and_async_calls(self) -> None:
        dom = adapter.build_seo_geo_call("seo_domains", "overview", "everyinfra.com")
        self.assertEqual(dom["seo_geo_catalog"], {"platforms": 20, "capabilities": 71, "sync": 64, "async": 7})
        self.assertEqual(dom["execution_mode"], "sync")
        self.assertIn("/en/seo-domains-api?ref=d2-skill44-raggeo-1231", dom["docs_url"])

        kw = adapter.build_seo_geo_call("keywords", "ideas", "remote mcp server")
        self.assertIn("/en/keywords-api?ref=d2-skill44-raggeo-1231", kw["docs_url"])

        bl = adapter.build_seo_geo_call("backlinks", "summary", "everyinfra.com")
        self.assertIn("/en/backlinks-api?ref=d2-skill44-raggeo-1231", bl["docs_url"])

        ai = adapter.build_seo_geo_call("ai_answers", "answer", "best pay as you go scraping api 2027")
        self.assertEqual(ai["execution_mode"], "async")
        self.assertEqual(ai["estimated_usd_per_call"], 0.00125)
        self.assertEqual(ai["pricing_md_url"], "https://everyinfra.com/en/pricing.md")
        self.assertEqual(ai["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")

    def test_rag_seo_geo_tco_estimate_tagged(self) -> None:
        tco = adapter.estimate_rag_seo_geo_tco_usd(
            rag_search_calls=30000,
            crosscheck_calls=5000,
            ai_answer_calls=10000,
            seo_domain_calls=200,
            external_saas_estimate_usd=598.0,
        )
        self.assertEqual(tco["external_comparison_basis"], "estimate")
        self.assertEqual(tco["everyinfra_basis"], "verified_live_catalog_rate")
        self.assertEqual(tco["everyinfra_monthly_usd"], 55.37)
        self.assertEqual(tco["monthly_savings_estimate_usd"], 542.63)
        self.assertGreater(tco["monthly_savings_estimate_pct"], 90.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)


if __name__ == "__main__":
    unittest.main()
