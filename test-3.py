

# ### **Вопрос 1 – Классы и объекты**

# # **RU:** Объясните, что такое класс и объект в Python. Приведите пример.
# # **EN:** Explain what a class and an object are in Python. Give an example.
# # **TJ:** Шарҳ диҳед, ки класс ва объект дар Python чистанд. Мисол биёред.


# # ### **Вопрос 2 – Атрибуты и методы**

# # **RU:** Чем отличаются атрибуты класса и атрибуты экземпляра? Что такое методы и для чего они нужны?
# # **EN:** What is the difference between class attributes and instance attributes? What are methods and why are they used?
# # **TJ:** Атрибутҳои класс ва атрибутҳои объект чӣ фарқ доранд? Методҳо чистанд ва барои чӣ истифода мешаванд?


# # ### **Вопрос 3 – Инкапсуляция**

# # **RU:** Что такое инкапсуляция в Python и как реализовать защищённые или приватные атрибуты?
# # **EN:** What is encapsulation in Python and how to implement protected or private attributes?
# # **TJ:** Инкапсуляция дар Python чист ва чӣ гуна атрибутҳои махфӣ ё ҳифзшударо эҷод кардан мумкин аст?
# икалупсия ин защита мебошад барои якчизро изменит кардан ва намемонад ки хамонро напримую иваз кунем

# # ### **Вопрос 4 – Наследование**

# # **RU:** Что такое наследование? Приведите пример, как создать  класс от родительского.
# # **EN:** What is inheritance? Give an example of creating a child class from a parent class.
# # **TJ:** Наследгирӣ чист? Мисол биёред, ки чӣ гуна синфи фарзанд аз синфи падар эҷод мешавад.

#vakte ki yak class atributoi digar classro megirat Наследгирӣ meboshat


# # ### **Вопрос 5 – Полиморфизм**

# # **RU:** Объясните, что такое полиморфизм и приведите пример метода, который переопределяется в дочерних классах.
# # **EN:** Explain what polymorphism is and give an example of a method overridden in child classes.
# # **TJ:** Полиморфизм чист ва мисоли методеро диҳед, ки дар синфҳои фарзандӣ бознавсозӣ мешавад.






# # ##TASKS



# # ## **Задача 1 – BankAccount / Счёт в банке / Ҳисоби бонкӣ**

# # **RU:** Создайте класс `BankAccount` с атрибутами `owner` (строка) и `balance` (по умолчанию 0).
# # Методы: `deposit(amount)` – пополнение, `withdraw(amount)` – снятие (если хватает средств, иначе `"Недостаточно средств"`), `__str__()` – вывод баланса.
# # **Задача:** Создать счёт `"Alice"` с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
# # *Объяснение:* Проверяет создание класса, методы и контроль баланса.

# # **EN:** Create a class `BankAccount` with attributes `owner` (string) and `balance` (default 0).
# # Methods: `deposit(amount)`, `withdraw(amount)` (check if enough balance, otherwise print `"Insufficient funds"`), `__str__()`.
# # **Task:** Create account `"Alice"` with 1000, deposit 500, withdraw 2000, print final balance.
# # *Explanation:* Tests class creation, methods, and balance control.

# # **TJ:** Синфи `BankAccount` бо хусусиятҳои `owner` (стринг) ва `balance` (бо арзиши 0) эҷод кунед.
# # Методҳо: `deposit(amount)`, `withdraw(amount)` (агар маблағ кофӣ бошад, набошад `"Недостаточно средств"`), `__str__()`.
# # **Вазифа:** Ҳисоби `"Alice"` бо 1000 эҷод кунед, 500 гузоред, 2000 бароред, натиҷаро чоп кунед.
# # *Шарҳ:* Маҳорати эҷоди класс, метод ва идоракунии маблағро месанҷад.







# # ## **Задача 2 – Student / Студент / Синф Student**

# # **RU:** Класс `Student` с атрибутами `name` и `score`.
# # Метод `is_passed()` возвращает True, если балл >= 60.
# # *Объяснение:* Проверка методов, условий и логики возврата True/False.

# # **EN:** Class `Student` with attributes `name` and `score`.
# # Method `is_passed()` returns True if score >= 60.
# # *Explanation:* Tests method logic and conditional return of True/False.

# # **TJ:** Синфи `Student` бо хусусиятҳои `name` ва `score`.
# # Метод `is_passed()` True бармегардонад, агар хол >= 60 бошад.
# # *Шарҳ:* Маҳорати метод ва шартҳои баргардонидани True/False-ро месанҷад.







# # ## **Задача 3 – User / Пользователь / Истифодабаранда**

# # **RU:** Атрибуты: `login`, защищённый `__password`.
# # Методы: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.

# # **EN:** Attributes: `login`, protected `__password`.
# # Methods: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Explanation:* Tests encapsulation and password handling methods.

# # **TJ:** Хусусиятҳо: `login`, махфӣ `__password`.
# # Методҳо: `check_password(p)` → True/False, `change_password(old, new)`.
# # *Шарҳ:* Маҳорати инкапсуляция ва идоракунии паролро месанҷад.







# # ## **Задача 4 – Product / Товар / Маҳсулот**

# # **RU:** Атрибуты: `name`, `price`, `quantity`.
# # Метод `total_price()` → общая стоимость.
# # *Объяснение:* Проверка расчёта на основе атрибутов.

# # **EN:** Attributes: `name`, `price`, `quantity`.
# # Method `total_price()` → total cost.
# # *Explanation:* Tests calculation using attributes.

# # **TJ:** Хусусиятҳо: `name`, `price`, `quantity`.
# # Метод `total_price()` → арзиши умумӣ.
# # *Шарҳ:* Маҳорати ҳисобкунии умумӣ бо истифода аз атрибутҳоро месанҷад.






# # ## **Задача 5 – Rectangle / Прямоугольник / Мукаммал**

# # **RU:** Атрибуты: `length`, `width`.
# # Методы: `area()` – площадь, `perimeter()` – периметр.
# # *Объяснение:* Проверка методов вычисления площади и периметра.

# # **EN:** Attributes: `length`, `width`.
# # Methods: `area()` – area, `perimeter()` – perimeter.
# # *Explanation:* Tests area and perimeter calculations.

# # **TJ:** Хусусиятҳо: `length`, `width`.
# # Методҳо: `area()` – масоҳат, `perimeter()` – периметр.
# # *Шарҳ:* Маҳорати ҳисоб кардани масоҳат ва периметрро месанҷад.







# # ## **Задача 6 – Car / Машина / Машина**

# # **RU:** Атрибуты: `brand`, `year`.
# # Метод `info()` → вывод данных.
# # *Объяснение:* Проверка атрибутов и метода для вывода информации.

# # **EN:** Attributes: `brand`, `year`.
# # Method `info()` → print data.
# # *Explanation:* Tests object attributes and information output method.

# # **TJ:** Хусусиятҳо: `brand`, `year`.
# # Метод `info()` → маълумотро чоп мекунад.
# # *Шарҳ:* Маҳорати атрибутҳо ва чоп кардани маълумотро месанҷад.









# # ## **Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед**

# # **RU:** Классы: `Car`, `Bike`.
# # Метод `move()` → вывод того, как они двигаются.
# # *Объяснение:* Проверка полиморфизма и переопределения методов.

# # **EN:** Classes: `Car`, `Bike`.
# # Method `move()` → print how they move.
# # *Explanation:* Tests polymorphism and method overriding.

# # **TJ:** Синфҳо: `Car`, `Bike`.
# # Метод `move()` → намоиш медиҳад, ки чӣ гуна ҳаракат мекунанд.
# # *Шарҳ:* Маҳорати полиморфизм ва бознавсозии методҳоро месанҷад.








# # ## **Задача 8 – Shape / Фигура / Шакл**

# # **RU:** Класс `Shape`. Дочерние: `Rectangle`, `Circle`.
# # Метод `area()`.
# # *Объяснение:* Проверка наследования и вычисления площади для разных фигур.

# # **EN:** Class `Shape`. Children: `Rectangle`, `Circle`.
# # Method `area()`.
# # *Explanation:* Tests inheritance and area calculation for different shapes.

# # **TJ:** Синфи `Shape`. Фарзандон: `Rectangle`, `Circle`.
# # Метод `area()`.
# # *Шарҳ:* Маҳорати меросгирӣ ва ҳисобкунии масоҳатро месанҷад.









# # ## **Задача 9 – Transport / Транспорт / Нақлиёт**

# # **RU:** Класс `Transport`. Дочерние: `Plane`, `Train`.
# # Метод `speed()`.
# # *Объяснение:* Проверка наследования и реализации методов в дочерних классах.

# # **EN:** Class `Transport`. Children: `Plane`, `Train`.
# # Method `speed()`.
# # *Explanation:* Tests inheritance and child class method implementation.

# # **TJ:** Синфи `Transport`. Фарзандон: `Plane`, `Train`.
# # Метод `speed()`.
# # *Шарҳ:* Маҳорати меросгирӣ ва иҷрои методҳоро месанҷад.









# # ## **Задача 10 – Book / Книга / Китоб**

# # **RU:** Атрибуты: `title`, `author`.
# # Создать объект и вывести данные.
# # *Объяснение:* Проверка создания объекта и доступа к атрибутам.

# # **EN:** Attributes: `title`, `author`.
# # Create an object and print data.
# # *Explanation:* Tests object creation and attribute access.

# # **TJ:** Хусусиятҳо: `title`, `author`.
# # Объект эҷод кунед ва маълумотро чоп кунед.
# # *Шарҳ:* Маҳорати эҷоди объект ва дастрасӣ ба атрибутҳоро месанҷад.

# #-----------------------------------------------------------------------------------


# # **RU:** Создайте класс `BankAccount` с атрибутами `owner` (строка) и `balance` (по умолчанию 0).
# # Методы: `deposit(amount)` – пополнение, `withdraw(amount)` – снятие (если хватает средств, иначе `"Недостаточно средств"`), `__str__()` – вывод баланса.
# # **Задача:** Создать счёт `"Alice"` с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
# # *Объяснение:* Проверяет создание класса, методы и контроль баланса.


# class BankAccount:
#     def __init__(self,ower,balance):
#         self.ower=ower
#         self.balance=balance

#     def deposit(self,amount):
#         self.amount=amount
#         self.balance = self.balance + amount
#         return self.balance

#     def withdraw(self,amount):
#         self.amount=amount
#         if self.amount>self.balance:
#             return "net deneg"
#         else:
#             return self.balance-self.amount

# a=BankAccount('ali',2000)
# print(a.deposit(500))
# print(a.withdraw(2000))

        


# #-----------------------------------------------------------------------------------

# # ## **Задача 2 – Student / Студент / Синф Student**

# # **RU:** Класс `Student` с атрибутами `name` и `score`.
# # Метод `is_passed()` возвращает True, если балл >= 60.
# # *Объяснение:* Проверка методов, условий и логики возврата True/False.

# # class  Student:
# #     def __init__(self,name,score):
# #         self.name=name
# #         self.score=score

# #     def is_passed(self):
# #         if self.score>=60:
# #             return 'true'
        
# #         return 'false'
        

# # a=Student('ali',70)
# # print(a.is_passed())

# #-----------------------------------------------------------------------------------

# # ## **Задача 6 – Car / Машина / Машина**

# # **RU:** Атрибуты: `brand`, `year`.
# # Метод `info()` → вывод данных.
# # *Объяснение:* Проверка атрибутов и метода для вывода информации.

# # class Car:
# #     def __init__(self,brand,year):
# #         self.brand=brand
# #         self.year=year

# #     def info(self):
# #         return f'бренд {self.brand} сол {self.year}'
    
# # a=Car('bmw',10)
# # print(a.info())

# #-----------------------------------------------------------------------------------

# # ## **Задача 4 – Product / Товар / Маҳсулот**

# # **RU:** Атрибуты: `name`, `price`, `quantity`.
# # Метод `total_price()` → общая стоимость.
# # *Объяснение:* Проверка расчёта на основе атрибутов.

# # **EN:** Attributes: `name`, `price`, `quantity`.
# # Method `total_price()` → total cost.
# # *Explanation:* Tests calculation using attributes.

# # **TJ:** Хусусиятҳо: `name`, `price`, `quantity`.
# # Метод `total_price()` → арзиши умумӣ.
# # *Шарҳ:* Маҳорати ҳисобкунии умумӣ бо истифода аз атрибутҳоро месанҷад.

# # class Product:
# #     def __init__(self,name,prise,quantity):
# #         self.name=name
# #         self.prise=prise
# #         self.quantity=quantity

# #     def total_price(self):
# #         return self.prise*self.quantity
    
# # a=Product('ali',10,5)
# # print(a.total_price())

# #-----------------------------------------------------------------------------------


# # ## **Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед**

# # **RU:** Классы: `Car`, `Bike`.
# # Метод `move()` → вывод того, как они двигаются.
# # *Объяснение:* Проверка полиморфизма и переопределения методов.

# # class car:
# #     def __init__(self,a):
# #         self.a=a

# #     def move(self):
# #         return f'car bo benzin meravad'
    
# # class bike:
# #      def __init__(self,a):
# #         self.a=a

# #      def move(self):
# #         return f'vtlik bo odam meravad'

# # a=car('bmw')
# # print(a.move())



# #-----------------------------------------------------------------------------------

# # **TJ:** Хусусиятҳо: `length`, `width`.
# # Методҳо: `area()` – масоҳат, `perimeter()` – периметр.
# # *Шарҳ:* Маҳорати ҳисоб кардани масоҳат ва периметрро месанҷад.

# # class Rectangle:
# #     def __init__(self,a,b):
# #         self.a=a
# #         self.b=b
# #     def area(self):
# #         return self.a*self.b
# #     def perimetr(self):
# #         return 2*(self.a+self.b)
    
# # a=Rectangle(5,10)
# # print(a.area())
# # print(a.perimetr())

# #-----------------------------------------------------------------------------------

# #  **RU:** Атрибуты: `login`, защищённый `__password`.
# # # Методы: `check_password(p)` → True/False, `change_password(old, new)`.
# # # *Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.


# class User:
#     def __init__(self, login, password):
#         self.login = login
#         self.__password = password  

#     def check_password(self, p):
#         return self.__password == p

#     def change_password(self, old, new):
#         if self.__password == old:
#             self.__password = new
#             return True
#         return False
    
# user = User("admin", "1234")

# print(user.check_password("1234"))  
# print(user.check_password("1111"))  