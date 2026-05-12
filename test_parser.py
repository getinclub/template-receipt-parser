# pyrefly: ignore [missing-import]
import pytest
from datetime import datetime
from parser import Receipt, Item

def test_item_model():
    item = Item(name="Apple", price="1.99")
    assert item.name == "Apple"
    assert item.price == 1.99

def test_receipt_model_basic():
    data = {
        "merchant_name": "Kroger",
        "date": "2023-11-01T12:00:00Z",
        "total_amount": 102.50,
        "items": [
            {"name": "Apple", "price": 1.99},
            {"name": "Banana", "price": 2.50}
        ]
    }
    
    receipt = Receipt(**data)
    
    assert receipt.merchant_name == "Kroger"
    assert isinstance(receipt.date, datetime), "date field must be a datetime object"
    assert receipt.total_amount == 102.50
    assert len(receipt.items) == 2
    assert isinstance(receipt.items[0], Item), "items must be a list of Item objects"

def test_receipt_model_validator():
    data = {
        "merchant_name": "Target",
        "date": "2023-11-01T12:00:00Z",
        "total_amount": "$45.99", # Note the dollar sign!
        "items": []
    }
    
    receipt = Receipt(**data)
    
    assert receipt.total_amount == 45.99, "total_amount validator failed to strip '$' and convert to float"
