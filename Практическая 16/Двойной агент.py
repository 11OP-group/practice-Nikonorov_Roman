a = set(input("ЦРУ: ").split())
b = set(input("МИ-6: ").split())
c = set(input("КГБ: ").split())

d = list((a & b) - c)
d.sort(reverse=True)

print(*d)