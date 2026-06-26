def bonus_calculator(sales, percent, minimum=1500):
    bonus=sales*percent
    if minimum>bonus:
        return minimum
    return bonus
print(bonus_calculator(50000,0.05))
print(bonus_calculator(10000,0.05, 3000))