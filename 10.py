raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]

print(*list(map(lambda x: x.strip(), raw_salaries)))