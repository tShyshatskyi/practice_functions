def bank_check(income, debt):
    if income <=0:
        return "Відмова, не правильний дохід"
    if debt/income*100>40:
        return "Відмова, високе кредитне навантаження"
    return(Схвалено)
print(bank_check(40000,18000))
