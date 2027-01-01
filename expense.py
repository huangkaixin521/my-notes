import os

expenses = []

if os.path.exists("expenses.txt"):
    with open("expenses.txt", "r", encoding="utf-8") as f:
        for line in f:
            item, amount = line.strip().split(",")
            expenses.append((item, float(amount)))

def add_expense():
    item = input("花了什么？")
    amount = float(input("花了多少钱？"))
    expenses.append((item, amount))
    with open("expenses.txt", "a", encoding="utf-8") as f:
        f.write(item + "," + str(amount) + "\n")
    print("记好了")

def show_expenses():
    total = 0
    for item, amount in expenses:
        print(item, amount, "元")
        total = total + amount
    print("总共花了", total, "元")

while True:
    print("1. 记一笔  2. 看账单  3. 退出")
    choice = input("选哪个？")
    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        break