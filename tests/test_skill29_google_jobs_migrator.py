#!/usr/bin/env python3
"""Offline unit tests for Skill #29 (google-jobs-serpapi-cse-2027-migrator/adapter.py)."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADAPTER_PATH = ROOT / "skills" / "google-jobs-serpapi-cse-2027-migrator" / "adapter.py"

spec = importlib.util.spec_from_file_location("skill29_adapter", ADAPTER_PATH)
assert spec and spec.loader
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


class TestSkill29GoogleJobsMigrator(unittest.TestCase):
    def test_google_jobs_search_payload_and_tco(self):
        plan = adapter.build_google_jobs_search_request("ml engineer", location="Remote", gl="US", monthly_calls=10_000)
        self.assertEqual(plan["endpoint"], "https://api.everyinfra.com/api/v1/social")
        self.assertEqual(plan["payload"]["platform"], "google_jobs")
        self.assertEqual(plan["payload"]["action"], "search")
        self.assertEqual(plan["payload"]["params"]["keyword"], "ml engineer")
        self.assertEqual(plan["payload"]["params"]["gl"], "us")
        self.assertEqual(plan["tco_estimate_usd"]["everyinfra_usd"], 6.0)
        self.assertEqual(plan["tco_estimate_usd"]["serpapi_reference_usd"], 150.0)
        self.assertEqual(plan["tco_estimate_usd"]["monthly_savings_usd"], 144.0)
        self.assertIn("ref=d2-skill29-jobs-1231", plan["docs_url"])

    def test_google_jobs_detail_payload(self):
        plan = adapter.build_google_jobs_detail_request("job_abc_123")
        self.assertEqual(plan["payload"], {"platform": "google_jobs", "action": "job_detail", "params": {"job_id": "job_abc_123"}})
        self.assertEqual(plan["rate_usd_per_1k"], 0.60)

    def test_cse_migration_payload_with_site_search(self):
        plan = adapter.build_cse_migration_request("asyncio gather", num=15, site_search="docs.python.org", monthly_calls=50_000)
        self.assertEqual(plan["endpoint"], "https://api.everyinfra.com/api/v1/search")
        self.assertEqual(plan["payload"]["tool"], "web")
        self.assertEqual(plan["payload"]["params"]["query"], "site:docs.python.org asyncio gather")
        self.assertEqual(plan["payload"]["params"]["num"], 15)
        self.assertLess(plan["tco_estimate_usd"]["everyinfra_usd"], plan["tco_estimate_usd"]["google_cse_legacy_usd"])

    def test_cli_offline_dry_run(self):
        r = subprocess.run(
            [sys.executable, str(ADAPTER_PATH), "jobs-search", "--q", "python developer", "--monthly-calls", "5000"],
            capture_output=True, text=True, check=True,
        )
        data = json.loads(r.stdout)
        self.assertEqual(data["mode"], "dry-run")
        self.assertEqual(data["payload"]["action"], "search")
        self.assertEqual(data["tco_estimate_usd"]["everyinfra_usd"], 3.0)


if __name__ == "__main__":
    unittest.main()
