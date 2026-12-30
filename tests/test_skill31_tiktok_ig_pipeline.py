import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "tiktok-comments-ig-reels-transcript-2027-pipeline"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill31_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill31TikTokIgPipeline(unittest.TestCase):
    def test_build_tiktok_comments_request_with_page_token(self) -> None:
        spec = adapter.build_tiktok_comments_request(
            "https://www.tiktok.com/@demo/video/7400000000000000001",
            page_token="tok_page_2",
        )
        self.assertEqual(spec["endpoint"], "https://api.everyinfra.com/api/v1/social")
        self.assertEqual(spec["payload"]["platform"], "tiktok")
        self.assertEqual(spec["payload"]["action"], "comments")
        self.assertEqual(spec["payload"]["params"]["page_token"], "tok_page_2")
        self.assertEqual(spec["estimated_usd_per_1k"], 0.56)
        self.assertEqual(spec["billing_guarantee"], "Failed synchronous calls are not charged")
        self.assertIn("?ref=d2-skill31-ttig-1231", spec["docs_url"])

    def test_collect_tiktok_comments_paginates_cleanly(self) -> None:
        pages = [
            (200, {"data": {"comments": [{"id": "c1"}, {"id": "c2"}], "next_page_token": "cur2"}}),
            (200, {"data": {"comments": [{"id": "c3"}], "next_page_token": None}}),
        ]
        seen_tokens = []

        def fake_req(url, key, payload):
            seen_tokens.append(payload["params"].get("page_token"))
            return pages.pop(0)

        res = adapter.collect_tiktok_comments_pages(
            "https://www.tiktok.com/@demo/video/7400000000000000001",
            api_key="test_key",
            max_pages=5,
            requester=fake_req,
        )
        self.assertEqual(res["pages_fetched"], 2)
        self.assertEqual(res["comments_count"], 3)
        self.assertEqual(seen_tokens, [None, "cur2"])

    def test_ig_transcript_sync_vs_async_202_routing(self) -> None:
        short_spec = adapter.build_ig_transcript_request(
            "https://www.instagram.com/reel/Cshort123/",
            duration_sec=45,
        )
        self.assertEqual(short_spec["execution_mode"], "sync")
        self.assertEqual(short_spec["expected_http_status"], 200)
        self.assertNotIn("mode", short_spec["payload"])
        self.assertEqual(short_spec["estimated_usd_per_1k"], 0.93)

        long_spec = adapter.build_ig_transcript_request(
            "https://www.instagram.com/reel/Clong987/",
            duration_sec=95,
        )
        self.assertEqual(long_spec["execution_mode"], "async")
        self.assertEqual(long_spec["expected_http_status"], 202)
        self.assertEqual(long_spec["payload"]["mode"], "async")
        self.assertEqual(long_spec["poll_endpoint_template"], "https://api.everyinfra.com/api/v1/jobs/{job_id}")

    def test_poll_async_job_reaches_completed(self) -> None:
        responses = [
            (200, {"status": "processing", "job_id": "job_99"}),
            (200, {"status": "completed", "job_id": "job_99", "data": {"transcript": "hello world"}}),
        ]
        polled_urls = []

        def fake_get(url, key, payload):
            polled_urls.append(url)
            return responses.pop(0)

        out = adapter.poll_async_job(
            "job_99",
            api_key="test_key",
            max_polls=4,
            interval_sec=0.0,
            requester=fake_get,
            sleeper=lambda _: None,
        )
        self.assertEqual(out["status"], "completed")
        self.assertEqual(out["polls"], 2)
        self.assertEqual(polled_urls[0], "https://api.everyinfra.com/api/v1/jobs/job_99")

    def test_pipeline_budget_usd(self) -> None:
        est = adapter.estimate_pipeline_budget_usd(tiktok_pages=20000, ig_transcripts=5000)
        self.assertEqual(est["tiktok_cost_usd"], 11.12)
        self.assertEqual(est["ig_cost_usd"], 4.655)
        self.assertEqual(est["total_usd"], 15.775)
        self.assertEqual(est["monthly_subscription_usd"], 0)


if __name__ == "__main__":
    unittest.main()
