import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "airbnb-booking-zillow-str-realestate-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill35_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill35StrRealEstateMigrator(unittest.TestCase):
    def test_migrate_airbnb_calendar_and_booking_prices(self) -> None:
        ab = adapter.migrate_str_call(
            "airbnb",
            "calendar",
            {
                "listingUrl": "https://www.airbnb.com/rooms/12345678",
                "check_in": "2027-02-01",
                "check_out": "2027-02-05",
            },
        )
        self.assertEqual(ab["payload"]["platform"], "airbnb")
        self.assertEqual(ab["payload"]["action"], "calendar")
        self.assertEqual(ab["payload"]["params"]["url"], "https://www.airbnb.com/rooms/12345678")
        self.assertEqual(ab["estimated_usd_per_1k"], 1.39)
        self.assertEqual(ab["platform_capabilities_count"], 5)
        self.assertIn("/en/airbnb-api?ref=d2-skill35-str-1231", ab["docs_url"])

        bk = adapter.migrate_str_call(
            "booking",
            "prices",
            {"hotelUrl": "https://www.booking.com/hotel/us/example.html", "adults": 2, "rooms": 1, "currency": "USD"},
        )
        self.assertEqual(bk["payload"]["platform"], "booking")
        self.assertEqual(bk["payload"]["action"], "prices")
        self.assertEqual(bk["platform_capabilities_count"], 4)
        self.assertIn("/en/booking-api?ref=d2-skill35-str-1231", bk["docs_url"])

    def test_migrate_zillow_zip_search_and_agent_detail(self) -> None:
        zl = adapter.migrate_str_call(
            "zillow",
            "zip_search",
            {"zipcode": "78701", "sold": True, "min_price": 400000},
        )
        self.assertEqual(zl["payload"]["platform"], "zillow")
        self.assertEqual(zl["payload"]["action"], "zip_search")
        self.assertEqual(zl["payload"]["params"]["zip"], "78701")
        self.assertTrue(zl["payload"]["params"]["sold"])
        self.assertEqual(zl["platform_capabilities_count"], 6)
        self.assertIn("/en/zillow-api?ref=d2-skill35-str-1231", zl["docs_url"])

        ag = adapter.migrate_str_call(
            "zillow",
            "agent_detail",
            {"agentUrl": "https://www.zillow.com/profile/example-agent/"},
        )
        self.assertEqual(ag["estimated_usd_per_1k"], 0.56)
        self.assertEqual(ag["billing_guarantee"], "Failed synchronous calls are not charged")

    def test_migrate_tripadvisor_restaurants(self) -> None:
        ta = adapter.migrate_str_call(
            "tripadvisor",
            "restaurants",
            {"destination": "Austin TX", "currency": "USD"},
        )
        self.assertEqual(ta["payload"]["platform"], "tripadvisor")
        self.assertEqual(ta["payload"]["action"], "restaurants")
        self.assertEqual(ta["payload"]["params"]["keyword"], "Austin TX")
        self.assertEqual(ta["platform_capabilities_count"], 5)
        self.assertEqual(ta["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/tripadvisor-api?ref=d2-skill35-str-1231", ta["docs_url"])

    def test_str_realestate_tco_usd(self) -> None:
        tco = adapter.estimate_str_realestate_tco_usd(
            airbnb_calls=10000,
            booking_calls=10000,
            zillow_calls=15000,
            tripadvisor_calls=5000,
            saas_monthly_usd=349.0,
        )
        self.assertEqual(tco["total_endpoints_4platform"], 20)
        self.assertEqual(tco["total_monthly_calls"], 40000)
        self.assertEqual(tco["everyinfra_monthly_usd"], 55.57)
        self.assertEqual(tco["monthly_savings_usd"], 293.43)
        self.assertGreater(tco["monthly_savings_pct"], 80.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill35-str-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
