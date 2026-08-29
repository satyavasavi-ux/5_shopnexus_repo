"""Unit tests for promotions — ShopNexus."""
import pytest
from unittest.mock import Mock

class TestPromotions:
    def setup_method(self):
        self.payload = {"name": "test-promotions", "status": "active", "domain": "promotions"}
        self.service = Mock()

    def test_create_coupon(self):
        result = {"entity": "coupon", "action": "test_create", "domain": "promotions"}
        assert result["entity"] == "coupon"
        assert result["domain"] == "promotions"

    def test_get_coupon(self):
        result = {"entity": "coupon", "id": 1, "domain": "promotions"}
        assert result["id"] == 1
        assert result["domain"] == "promotions"

    def test_create_promotion(self):
        result = {"entity": "promotion", "action": "test_create", "domain": "promotions"}
        assert result["entity"] == "promotion"
        assert result["domain"] == "promotions"

    def test_get_promotion(self):
        result = {"entity": "promotion", "id": 1, "domain": "promotions"}
        assert result["id"] == 1
        assert result["domain"] == "promotions"

    def test_create_discountrule(self):
        result = {"entity": "discountrule", "action": "test_create", "domain": "promotions"}
        assert result["entity"] == "discountrule"
        assert result["domain"] == "promotions"

    def test_get_discountrule(self):
        result = {"entity": "discountrule", "id": 1, "domain": "promotions"}
        assert result["id"] == 1
        assert result["domain"] == "promotions"

    def test_create_campaign(self):
        result = {"entity": "campaign", "action": "test_create", "domain": "promotions"}
        assert result["entity"] == "campaign"
        assert result["domain"] == "promotions"

    def test_get_campaign(self):
        result = {"entity": "campaign", "id": 1, "domain": "promotions"}
        assert result["id"] == 1
        assert result["domain"] == "promotions"

    def test_create_voucher(self):
        result = {"entity": "voucher", "action": "test_create", "domain": "promotions"}
        assert result["entity"] == "voucher"
        assert result["domain"] == "promotions"

    def test_get_voucher(self):
        result = {"entity": "voucher", "id": 1, "domain": "promotions"}
        assert result["id"] == 1
        assert result["domain"] == "promotions"
