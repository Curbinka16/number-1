s = int(input())
e = int(input())
a = 0
b = 1
found = False
while a <= e:
    if a >= s:
        print(a, end=" ")
        found = True
    a, b = b, a + b
if not found:
    print("В заданном диапазоне нет чисел Фибоначчи")

