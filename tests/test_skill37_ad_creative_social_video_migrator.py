import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "facebook-tiktok-instagram-ad-creative-social-video-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill37_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill37AdCreativeSocialVideoMigrator(unittest.TestCase):
    def test_migrate_facebook_ads_and_tiktok_comments(self) -> None:
        fb = adapter.migrate_ad_video_call(
            "facebook", "ads", {"q": "collagen peptides", "country": "US", "status": "ACTIVE"}
        )
        self.assertEqual(fb["payload"]["platform"], "facebook")
        self.assertEqual(fb["payload"]["action"], "ads")
        self.assertEqual(fb["payload"]["params"]["keyword"], "collagen peptides")
        self.assertEqual(fb["estimated_usd_per_1k"], 11.79)
        self.assertEqual(fb["platform_capabilities_count"], 21)
        self.assertIn("/en/facebook-api?ref=d2-skill37-adsvid-1231", fb["docs_url"])

        tt = adapter.migrate_ad_video_call(
            "tiktok", "comments", {"videoUrl": "https://www.tiktok.com/@demo/video/7400000000000000001"}
        )
        self.assertEqual(tt["estimated_usd_per_1k"], 0.56)
        self.assertEqual(tt["platform_capabilities_count"], 48)
        self.assertIn("/en/tiktok-api?ref=d2-skill37-adsvid-1231", tt["docs_url"])

    def test_migrate_instagram_post_transcript_sync_vs_async(self) -> None:
        ig_sync = adapter.migrate_ad_video_call(
            "instagram",
            "post_transcript",
            {"reelUrl": "https://www.instagram.com/reel/Cshort/", "duration_sec": 30},
        )
        self.assertEqual(ig_sync["execution_mode"], "sync")
        self.assertEqual(ig_sync["expected_http_status"], 200)
        self.assertEqual(ig_sync["estimated_usd_per_1k"], 0.93)
        self.assertIn("/en/instagram-api/post_transcript?ref=d2-skill37-adsvid-1231", ig_sync["docs_url"])

        ig_async = adapter.migrate_ad_video_call(
            "instagram",
            "post_transcript",
            {"reelUrl": "https://www.instagram.com/reel/Clong/", "duration_sec": 95},
        )
        self.assertEqual(ig_async["execution_mode"], "async")
        self.assertEqual(ig_async["expected_http_status"], 202)
        self.assertEqual(ig_async["payload"]["mode"], "async")
        self.assertEqual(ig_async["poll_endpoint_template"], "https://api.everyinfra.com/api/v1/jobs/{job_id}")

    def test_migrate_youtube_transcript(self) -> None:
        yt = adapter.migrate_ad_video_call(
            "youtube", "transcript", {"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "language": "en"}
        )
        self.assertEqual(yt["payload"]["platform"], "youtube")
        self.assertEqual(yt["estimated_usd_per_1k"], 0.56)
        self.assertEqual(yt["platform_capabilities_count"], 32)
        self.assertEqual(yt["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertEqual(yt["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/youtube-api?ref=d2-skill37-adsvid-1231", yt["docs_url"])

    def test_ad_creative_social_video_tco_usd(self) -> None:
        tco = adapter.estimate_ad_video_tco_usd(
            fb_ads_calls=1500,
            tiktok_calls=25000,
            ig_transcript_calls=10000,
            youtube_calls=15000,
            saas_monthly_usd=399.0,
        )
        self.assertEqual(tco["total_endpoints_4platform"], 141)
        self.assertEqual(tco["total_monthly_calls"], 51500)
        self.assertEqual(tco["everyinfra_monthly_usd"], 49.24)
        self.assertEqual(tco["monthly_savings_usd"], 349.76)
        self.assertGreater(tco["monthly_savings_pct"], 85.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill37-adsvid-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
