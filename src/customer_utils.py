def categorize_spending(amount):

    if amount >= 10000:
        return "Premium"
    elif amount >= 5000:
        return "Regular"
    else:
        return "Budget"
