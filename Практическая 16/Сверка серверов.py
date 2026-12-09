a = set(input("Сервер A: ").split())
b = set(input("Сервер B: ").split())

c = list(a & b)
c.sort()

d = list(a - b)
d.sort()

print("Общие:", *c)
print("Потерянные:", *d)