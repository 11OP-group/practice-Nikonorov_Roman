a = set(input("База данных: ").split())
b = input("Входящие ID: ").split()

for i in b:
    if i in a:
        print("OK")
    else:
        print("ADDED")