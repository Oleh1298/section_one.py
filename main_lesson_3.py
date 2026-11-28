#  задання 1
password = "mysecretpassword"
user_password = input("Enter your password:")
if user_password == password:
    print("Access granted.")
else:
        print("Access denied. Incorrect password")
#  задання 2
pogoda = input ("напишіть погоду (sunny, rainy, cloudy):")
if pogoda =="sunny":
      print("вдягнутися легко")
elif pogoda == "rainy":
      print("вдягтися тепло, взяти зонтик")
elif pogoda == "cloudy":
      print("вдягнутись зруно та взяти легну куртку")
else:
      print("Невідомий тип погоди. Введіть sunny, rainy або cloudy")
#  задання 3
path = input("Куда ви хочете піти? (1, 2, 3):")
if path == "1":
      print('ви знайшли скарб!')
elif path == "2":
      print('ти вийшов з пичери!')
elif path == "3":
      print('ти в пастці!')
else:
      print('такого варіанту немає!')
      #  задання 4
user_name = input("введіть своє ім'я:")
print(f"привіт {user_name}! Ласкаво просимо на квіз!")
answer_1 = input("яка столиці України? \nнапиши:")
if answer_1.upper() == "КИЇВ":
      print ("Правильно!")
else:
      print("Неправильно! Правильна відповід Київ")

answer_2 = input("Яка найбільша планета Сонячної системи? \nнапиши:")
if answer_2.upper() == "ЮПІТЕР":
      print ("Правильно!")
else:
      print("Неправильно! Правильна відповід Юпітер")

answer_3 = input("Яка країна має форму чобота? \nнапиши:")
if answer_3.upper() == "ІТАЛІЯ":
      print ("Правильно!")
else:
      print("Неправильно! Правильна відповід Італія")