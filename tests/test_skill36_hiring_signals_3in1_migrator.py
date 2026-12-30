import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "google-jobs-linkedin-ats-hiring-signals-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill36_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill36HiringSignals3In1Migrator(unittest.TestCase):
    def test_migrate_google_jobs_search_and_detail(self) -> None:
        s = adapter.migrate_hiring_signal_call(
            "google_jobs",
            "search",
            {"q": "founding ai engineer", "location": "San Francisco, CA", "remote_only": True, "gl": "US"},
        )
        self.assertEqual(s["payload"]["platform"], "google_jobs")
        self.assertEqual(s["payload"]["action"], "search")
        self.assertEqual(s["payload"]["params"]["keyword"], "founding ai engineer")
        self.assertEqual(s["payload"]["params"]["country"], "US")
        self.assertEqual(s["estimated_usd_per_1k"], 0.60)
        self.assertEqual(s["platform_capabilities_count"], 2)
        self.assertIn("/en/google-jobs-api?ref=d2-skill36-jobs-1231", s["docs_url"])

        d = adapter.migrate_hiring_signal_call("google_jobs", "job_detail", {"jobId": "gj_991"})
        self.assertEqual(d["payload"]["params"]["job_id"], "gj_991")

    def test_migrate_linkedin_jobs_and_employees(self) -> None:
        jobs = adapter.migrate_hiring_signal_call(
            "linkedin", "jobs", {"title": "VP Sales", "location": "New York"}
        )
        self.assertEqual(jobs["payload"]["platform"], "linkedin")
        self.assertEqual(jobs["payload"]["params"]["keyword"], "VP Sales")
        self.assertEqual(jobs["estimated_usd_per_1k"], 0.56)
        self.assertEqual(jobs["platform_capabilities_count"], 18)
        self.assertIn("/en/linkedin-api?ref=d2-skill36-jobs-1231", jobs["docs_url"])

        emp = adapter.migrate_hiring_signal_call("linkedin", "employees", {"companySlug": "anthropic"})
        self.assertEqual(emp["payload"]["params"]["company"], "anthropic")
        self.assertEqual(emp["estimated_usd_per_1k"], 0.79)

    def test_migrate_ats_jobs_company_and_detail(self) -> None:
        co = adapter.migrate_hiring_signal_call(
            "ats_jobs",
            "company_jobs",
            {"companySlug": "stripe", "department": "engineering", "workplace_type": "remote"},
        )
        self.assertEqual(co["payload"]["platform"], "ats_jobs")
        self.assertEqual(co["payload"]["action"], "company_jobs")
        self.assertEqual(co["payload"]["params"]["company"], "stripe")
        self.assertEqual(co["estimated_usd_per_1k"], 11.19)
        self.assertEqual(co["platform_capabilities_count"], 17)
        self.assertEqual(co["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/ats-jobs-api?ref=d2-skill36-jobs-1231", co["docs_url"])

        det = adapter.migrate_hiring_signal_call("ats_jobs", "job_detail", {"jobId": "ats_77"})
        self.assertEqual(det["estimated_usd_per_1k"], 0.56)
        self.assertEqual(det["billing_guarantee"], "Failed synchronous calls are not charged")

    def test_hiring_signals_tco_usd(self) -> None:
        tco = adapter.estimate_hiring_signals_tco_usd(
            google_jobs_calls=20000,
            linkedin_calls=20000,
            ats_company_calls=2000,
            ats_detail_calls=5000,
            saas_monthly_usd=499.0,
        )
        self.assertEqual(tco["total_endpoints_3in1"], 37)
        self.assertEqual(tco["total_monthly_calls"], 47000)
        self.assertEqual(tco["everyinfra_monthly_usd"], 48.23)
        self.assertEqual(tco["monthly_savings_usd"], 450.77)
        self.assertGreater(tco["monthly_savings_pct"], 90.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill36-jobs-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
