import random

answer = random.randint(1, 100)
print("我想了一个 1 到 100 的数字，你来猜！")

while True:
    guess = int(input("你猜是几？"))
    if guess < answer:
        print("太小了")
    elif guess > answer:
        print("太大了")
    else:
        print("猜对了！就是", answer)
        break