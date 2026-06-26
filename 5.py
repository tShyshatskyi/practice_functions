def shops_plan(*args):
    plan=args[0]
    counter = 0
    for i in args:
        if i>plan:
            counter+=1
    return (sum(args)-args[0]), counter

print(*shops_plan(50000, 45000, 52000, 60000, 30000))
