money = int(input())
coin = [500, 100, 50, 10, 1]
count = 0
for i in range(5):
    count += money // coin[i]
    money %= coin[i]
print(count)
