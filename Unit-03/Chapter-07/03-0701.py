N = int(input())

revenue = 0

for i in range(N):
    price = float(input())
    revenue = revenue + price

print("revenue made: $" + str(round(revenue, 2)))