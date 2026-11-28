# my_dict = {"name":"Oleh", "age":"12", "cite":"Paris"}
# print(my_dict["name"])

phone_dict= { }

print("1. Додати контакт")
print("2. Пошук контакту")
print("3. Видалити контакт")

comand = input("Введіть команду: ")

if comand == "1":
    print("Додавання")
    name = input("name: ")
    phone = input("phone: ")
    phone_dict[name] = phone
    print(f"Контакт {name} додано до телефонної книги")
elif comand == "2":
    print("Пошук")
elif comand == "3":
    print("Видалення")