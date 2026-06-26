def bank_convertor(amount, rate, fee_percentage=0):
    converted_amount = amount * rate +amount * fee_percentage
    return converted_amount
print(bank_convertor(1000, 41.5, 0.02))
print(bank_convertor(1000, 41.5,))