def premia_calculator(*args):
    premia=0
    for i in args:
        if i>=50000:
            premia+=i*0.1
        elif i>=10000:
            premia+=i*0.05
    return premia
print(premia_calculator(5000, 12000, 60000, 8000))
