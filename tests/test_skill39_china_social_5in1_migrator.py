import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "xiaohongshu-douyin-bilibili-weibo-zhihu-china-social-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill39_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill39ChinaSocial5In1Migrator(unittest.TestCase):
    def test_migrate_xiaohongshu_and_douyin(self) -> None:
        xhs = adapter.migrate_china_social_call(
            "xiaohongshu", "search", {"q": "matcha skincare", "sort": "general"}
        )
        self.assertEqual(xhs["payload"]["platform"], "xiaohongshu")
        self.assertEqual(xhs["estimated_usd_per_1k"], 5.56)
        self.assertEqual(xhs["platform_capabilities_count"], 23)
        self.assertEqual(xhs["native_md_url"], "https://everyinfra.com/en/xiaohongshu-api.md")
        self.assertIn("/en/xiaohongshu-api?ref=d2-skill39-cnsoc-1231", xhs["docs_url"])

        dy = adapter.migrate_china_social_call(
            "douyin", "video", {"videoUrl": "https://www.douyin.com/video/7400000000000000001"}
        )
        self.assertEqual(dy["estimated_usd_per_1k"], 0.56)
        self.assertEqual(dy["platform_capabilities_count"], 64)
        self.assertEqual(dy["native_md_url"], "https://everyinfra.com/en/douyin-api.md")

    def test_migrate_bilibili_weibo_zhihu(self) -> None:
        bili = adapter.migrate_china_social_call("bilibili", "comments", {"url": "https://www.bilibili.com/video/BV1xx411c7mD"})
        self.assertEqual(bili["platform_capabilities_count"], 47)
        self.assertEqual(bili["native_md_url"], "https://everyinfra.com/en/bilibili-api.md")

        wb = adapter.migrate_china_social_call("weibo", "trending", {"board": "realtimehot"})
        self.assertEqual(wb["platform_capabilities_count"], 65)
        self.assertEqual(wb["native_md_url"], "https://everyinfra.com/en/weibo-api.md")

        zh = adapter.migrate_china_social_call("zhihu", "search", {"q": "EV battery range", "sort": "upvoted"})
        self.assertEqual(zh["estimated_usd_per_1k"], 0.79)
        self.assertEqual(zh["platform_capabilities_count"], 33)
        self.assertEqual(zh["native_md_url"], "https://everyinfra.com/en/zhihu-api.md")
        self.assertEqual(zh["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertEqual(zh["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")

    def test_china_social_5in1_tco_usd(self) -> None:
        tco = adapter.estimate_china_social_tco_usd(
            xhs_calls=5000,
            douyin_calls=15000,
            bilibili_calls=15000,
            weibo_calls=15000,
            zhihu_calls=10000,
            saas_monthly_usd=499.0,
        )
        self.assertEqual(tco["total_endpoints_5in1"], 232)
        self.assertEqual(tco["total_monthly_calls"], 60000)
        self.assertEqual(tco["everyinfra_monthly_usd"], 64.47)
        self.assertEqual(tco["monthly_savings_usd"], 434.53)
        self.assertGreater(tco["monthly_savings_pct"], 85.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill39-cnsoc-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
