#  задання 1
print(bool("текст"))
print(bool(1))
print(bool(0))
#  задання 2
num_1 = int(input("Введи ЦІЛЕ число: "))
result = num_1 %2
if result == 0:
    print("Парне!")
elif result != 0:
    print("Не парне!")
else:
    print("Це не ціле число, введіть ціле")
#  задання 3
charge = int(input("введіть рівень заряду: "))
if charge<=20:
    print ("підключить до джерела живлення!")
elif charge>=20:
    print ("Не підключайте до джерела живлення!")
else:
    print("Введіть число (ціле!)")
#  задання 4
age = int(input("введіть всій вік:"))
if age>=18:
    print ("Повнолітний")
else:
    print("Не повнолітний")
#  задання 5
hour = int(input("введіть годину:"))
if hour<=11:
    print ("Закрито")
elif charge>=22:
    print ("Закрито")
else:
    print("Відчинено")