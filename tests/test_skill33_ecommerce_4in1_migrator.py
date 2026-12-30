import importlib.util
import pathlib
import unittest

ADAPTER_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    / "skills"
    / "amazon-walmart-ebay-etsy-ecommerce-2027-migrator"
    / "adapter.py"
)
SPEC = importlib.util.spec_from_file_location("skill33_adapter", ADAPTER_PATH)
assert SPEC and SPEC.loader
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)


class TestSkill33Ecommerce4In1Migrator(unittest.TestCase):
    def test_migrate_amazon_search_and_reviews(self) -> None:
        s_out = adapter.migrate_ecommerce_call(
            "amazon", "search", {"q": "noise cancelling headphones", "domain": "amazon.com"}
        )
        self.assertEqual(s_out["payload"]["platform"], "amazon")
        self.assertEqual(s_out["payload"]["action"], "search")
        self.assertEqual(s_out["payload"]["params"]["keyword"], "noise cancelling headphones")
        self.assertEqual(s_out["estimated_usd_per_1k"], 2.24)
        self.assertEqual(s_out["marketplace_capabilities_count"], 20)
        self.assertIn("/en/amazon-api?ref=d2-skill33-ecom-1231", s_out["docs_url"])

        r_out = adapter.migrate_ecommerce_call(
            "amazon", "reviews", {"productUrl": "https://www.amazon.com/dp/B09EXAMPLE"}
        )
        self.assertEqual(r_out["estimated_usd_per_1k"], 1.39)
        self.assertEqual(r_out["billing_guarantee"], "Failed synchronous calls are not charged")

    def test_migrate_walmart_seller_products(self) -> None:
        out = adapter.migrate_ecommerce_call(
            "walmart", "seller_products", {"sellerId": "100001234", "sort": "best_seller"}
        )
        self.assertEqual(out["payload"]["platform"], "walmart")
        self.assertEqual(out["payload"]["action"], "seller_products")
        self.assertEqual(out["payload"]["params"]["seller_id"], "100001234")
        self.assertEqual(out["estimated_usd_per_1k"], 0.56)
        self.assertEqual(out["marketplace_capabilities_count"], 11)
        self.assertIn("/en/walmart-api?ref=d2-skill33-ecom-1231", out["docs_url"])

    def test_migrate_ebay_sold_and_product_detail(self) -> None:
        sold = adapter.migrate_ecommerce_call(
            "ebay", "sold", {"q": "mechanical keyboard", "days": 30, "min_price": 50}
        )
        self.assertEqual(sold["payload"]["platform"], "ebay")
        self.assertEqual(sold["payload"]["action"], "sold")
        self.assertEqual(sold["payload"]["params"]["days"], 30)
        self.assertEqual(sold["estimated_usd_per_1k"], 1.39)
        self.assertEqual(sold["marketplace_capabilities_count"], 10)

        det = adapter.migrate_ecommerce_call(
            "ebay", "product_detail", {"item_url": "https://www.ebay.com/itm/1234567890"}
        )
        self.assertEqual(det["estimated_usd_per_1k"], 0.96)
        self.assertIn("/en/ebay-api?ref=d2-skill33-ecom-1231", det["docs_url"])

    def test_migrate_etsy_shop_listings(self) -> None:
        out = adapter.migrate_ecommerce_call(
            "etsy", "shop_listings", {"shopName": "HandmadeCeramicStudio", "sort": "price_asc"}
        )
        self.assertEqual(out["payload"]["platform"], "etsy")
        self.assertEqual(out["payload"]["action"], "shop_listings")
        self.assertEqual(out["payload"]["params"]["shop"], "HandmadeCeramicStudio")
        self.assertEqual(out["estimated_usd_per_1k"], 0.56)
        self.assertEqual(out["marketplace_capabilities_count"], 6)
        self.assertEqual(out["mcp_spec_url"], "https://everyinfra.com/en/mcp-server.md")
        self.assertIn("/en/etsy-api?ref=d2-skill33-ecom-1231", out["docs_url"])

    def test_4in1_ecommerce_tco_usd(self) -> None:
        tco = adapter.estimate_4in1_tco_usd(
            amazon_calls=20000,
            walmart_calls=15000,
            ebay_calls=15000,
            etsy_calls=10000,
            vendor_subscriptions_usd=297.0,
        )
        self.assertEqual(tco["total_endpoints_4in1"], 47)
        self.assertEqual(tco["total_monthly_calls"], 60000)
        self.assertEqual(tco["everyinfra_monthly_usd"], 68.55)
        self.assertEqual(tco["monthly_savings_usd"], 228.45)
        self.assertGreater(tco["monthly_savings_pct"], 75.0)
        self.assertEqual(tco["everyinfra_monthly_floor_usd"], 0)
        self.assertIn("/en/pricing?ref=d2-skill33-ecom-1231", tco["pricing_url"])


if __name__ == "__main__":
    unittest.main()
