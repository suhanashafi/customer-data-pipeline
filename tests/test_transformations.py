from src.customer_utils import categorize_spending

def test_premium_customer():
    assert categorize_spending(12000) == "Premium"

def test_regular_customer():
    assert categorize_spending(8000) == "Regular"

def test_budget_customer():
    assert categorize_spending(2000) == "Budget"
