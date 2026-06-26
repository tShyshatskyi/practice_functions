clients = ["Олександр", "Яна", "Костянтин", "Іван", "Марія"]
print(*sorted(clients, key=lambda x: len(x)))