def calculate_revenue_after_tax(income, expenses):
    revenue=income-expenses
    final=revenue-revenue*0.18
    if income>expenses:
        return final
    return 0
print(calculate_revenue_after_tax(500000, 350000))