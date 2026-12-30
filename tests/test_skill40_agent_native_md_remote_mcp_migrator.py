import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "agent-native-markdown-docs-remote-mcp-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill40_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill40AgentNativeMdRemoteMcpMigrator(unittest.TestCase):
    def test_token_and_usd_savings_calculation(self) -> None:
        out = adapter.estimate_token_and_usd_savings(
            doc_fetches_per_day=200,
            local_mcp_tools=80,
            turns_per_day=500,
            input_usd_per_1m_tokens=4.0,
        )
        self.assertEqual(out["empirical_html_vs_md_reduction_pct"], 94.8)
        self.assertEqual(out["remote_mcp_fixed_meta_tools"], 10)
        self.assertGreater(out["total_monthly_tokens_saved"], 600_000_000)
        self.assertGreater(out["estimated_monthly_llm_usd_saved"], 2000.0)
        self.assertEqual(out["everyinfra_monthly_floor_usd"], 0)
        self.assertEqual(out["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertEqual(out["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")

    def test_remote_mcp_configs_all_profiles(self) -> None:
        c1 = adapter.build_remote_mcp_config(profile="oauth21-meta10", client="claude-code")
        self.assertEqual(c1["tools_exposed"], 10)
        self.assertEqual(c1["config"]["mcpServers"]["everyinfra"]["url"], "https://everyinfra.com/mcp")
        self.assertIn("/en/mcp-server?ref=d2-skill40-mcpmd-1231", c1["docs_url"])

        c2 = adapter.build_remote_mcp_config(profile="bearer-meta10", client="vscode")
        self.assertIn("servers", c2["config"])
        self.assertEqual(c2["config"]["servers"]["everyinfra"]["url"], "https://api.everyinfra.com/mcp")

        c3 = adapter.build_remote_mcp_config(profile="oauth21-all", client="cursor")
        self.assertEqual(c3["config"]["mcpServers"]["everyinfra"]["url"], "https://api.everyinfra.com/mcp/all")
        self.assertEqual(c3["catalog_coverage"]["platforms"], 184)
        self.assertEqual(c3["catalog_coverage"]["data_capabilities"], 1903)

    def test_google_cse_2027_migration(self) -> None:
        cse = adapter.migrate_google_cse_query("remote mcp server specification 2027", monthly_queries=50000)
        self.assertEqual(cse["endpoint"], "https://api.everyinfra.com/api/v1/search")
        self.assertEqual(cse["legacy_google_cse_usd"], 250.0)
        self.assertEqual(cse["everyinfra_search_usd"], 34.7)
        self.assertEqual(cse["monthly_savings_usd"], 215.3)
        self.assertEqual(cse["native_md_url"], "https://everyinfra.com/en/alternatives/google-custom-search.md")
        self.assertIn("?ref=d2-skill40-mcpmd-1231", cse["docs_url"])

    def test_native_md_registry_has_flagships(self) -> None:
        self.assertGreaterEqual(len(adapter.NATIVE_MD_REGISTRY), 8)
        for key in ("mcp-server", "google-custom-search", "google-jobs", "xiaohongshu", "douyin", "bilibili", "weibo", "zhihu"):
            self.assertIn(key, adapter.NATIVE_MD_REGISTRY)
            self.assertTrue(adapter.NATIVE_MD_REGISTRY[key]["md_url"].endswith(".md"))


if __name__ == "__main__":
    unittest.main()
