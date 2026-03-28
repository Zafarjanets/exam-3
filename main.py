# ### **Вопрос 1 – Классы и объекты**
# **RU:** Объясните, что такое класс и объект в Python. Приведите пример.
# **EN:** Explain what a class and an object are in Python. Give an example.
# **TJ:** Шарҳ диҳед, ки класс ва объект дар Python чистанд. Мисол биёред.
# класи эта шаблон для создание обектов а обексти эта эксемпляр класа  
# Нaример: У нас ест бумага которая ест в нем плани для создание обекта и один болшой лист наш обект которий типа копирован из класаа
# ### **Вопрос 2 – Атрибуты и методы**
# **RU:** Чем отличаются атрибуты класса и атрибуты экземпляра? Что такое методы и для чего они нужны?
# **EN:** What is the difference between class attributes and instance attributes? What are methods and why are they used?
# **TJ:** Атрибутҳои класс ва атрибутҳои объект чӣ фарқ доранд? Методҳо чистанд ва барои чӣ истифода мешаванд?


# ### **Вопрос 3 – Инкапсуляция**
# **RU:** Что такое инкапсуляция в Python и как реализовать защищённые или приватные атрибуты?
# **EN:** What is encapsulation in Python and how to implement protected or private attributes?
# **TJ:** Инкапсуляция дар Python чист ва чӣ гуна атрибутҳои махфӣ ё ҳифзшударо эҷод кардан мумкин аст?
# ------------------------------------------------------------------------------------------------------------
# Инкапсуляция ин зашита даних мебошад типа барои ягончизро изменит кардан ба мо ичозад намедихад на примую даниамонро алиш кунем 
# агар хамон атрибут защищони бощад мо ба метод метонем иваз карда ва ба хамон атрибут доступ пайдо кунем 


# ### **Вопрос 4 – Наследование**
# **RU:** Что такое наследование? Приведите пример, как создать дочерний класс от родительского.
# **EN:** What is inheritance? Give an example of creating a child class from a parent class.
# **TJ:** Наследгирӣ чист? Мисол биёред, ки чӣ гуна синфи фарзанд аз синфи падар эҷод мешавад.


# ### **Вопрос 5 – Полиморфизм**
# **RU:** Объясните, что такое полиморфизм и приведите пример метода, который переопределяется в дочерних классах.
# **EN:** Explain what polymorphism is and give an example of a method overridden in child classes.
# **TJ:** Полиморфизм чист ва мисоли методеро диҳед, ки дар синфҳои фарзандӣ бознавсозӣ мешавад.






# # # --->TASKS
 


# ## **Задача 1 – BankAccount / Счёт в банке / Ҳисоби бонкӣ**

# **RU:** Создайте класс `BankAccount` с атрибутами `owner` (строка) и `balance` (по умолчанию 0).
# Методы: `deposit(amount)` – пополнение, `withdraw(amount)` – снятие (если хватает средств, иначе `"Недостаточно средств"`), `__str__()` – вывод баланса.
# **Задача:** Создать счёт `"Alice"` с балансом 1000, внести 500, снять 2000 и вывести итоговый баланс.
# *Объяснение:* Проверяет создание класса, методы и контроль баланса.

# **EN:** Create a class `BankAccount` with attributes `owner` (string) and `balance` (default 0).
# Methods: `deposit(amount)`, `withdraw(amount)` (check if enough balance, otherwise print `"Insufficient funds"`), `__str__()`.
# **Task:** Create account `"Alice"` with 1000, deposit 500, withdraw 2000, print final balance.
# *Explanation:* Tests class creation, methods, and balance control.

# **TJ:** Синфи `BankAccount` бо хусусиятҳои `owner` (стринг) ва `balance` (бо арзиши 0) эҷод кунед.
# Методҳо: `deposit(amount)`, `withdraw(amount)` (агар маблағ кофӣ бошад, набошад `"Недостаточно средств"`), `__str__()`.
# **Вазифа:** Ҳисоби `"Alice"` бо 1000 эҷод кунед, 500 гузоред, 2000 бароред, натиҷаро чоп кунед.
# *Шарҳ:* Маҳорати эҷоди класс, метод ва идоракунии маблағро месанҷад.
# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner=owner
#         self.balance=balance
#     def d(self,amount):
#         self.balance= self.balance+ amount
#     def w(self, amount):
#         if self.balance>=amount:
#             self.balance=self.balance-amount
#         else:
#             print("No maney")
#     def display(self):
#         print("Owner:", self.owner, ", Balance:", self.balance)
# acc = BankAccount("Ali", 1000)
# acc.d(500)
# acc.w(200)
# acc.display()
    






# ## **Задача 2 – Student / Студент / Синф Student**

# **RU:** Класс `Student` с атрибутами `name` и `score`.
# Метод `is_passed()` возвращает True, если балл >= 60.
# *Объяснение:* Проверка методов, условий и логики возврата True/False.

# **EN:** Class `Student` with attributes `name` and `score`.
# Method `is_passed()` returns True if score >= 60.
# *Explanation:* Tests method logic and conditional return of True/False.

# **TJ:** Синфи `Student` бо хусусиятҳои `name` ва `score`.
# Метод `is_passed()` True бармегардонад, агар хол >= 60 бошад.
# *Шарҳ:* Маҳорати метод ва шартҳои баргардонидани True/False-ро месанҷад.
# class Student:
#     def __init__(self,name,score):
#         self.name=name
#         self.score=score
#     def is_passed(self):
#         if self.score>=60:
#             return True
#         return False
# a=Student('ali',60)
# print(a.is_passed())
        







# ## **Задача 3 – User / Пользователь / Истифодабаранда**

# **RU:** Атрибуты: `login`, защищённый `__password`.
# Методы: `check_password(p)` → True/False, `change_password(old, new)`.
# *Объяснение:* Проверка инкапсуляции и методов для проверки и изменения пароля.

# **EN:** Attributes: `login`, protected `__password`.
# Methods: `check_password(p)` → True/False, `change_password(old, new)`.
# *Explanation:* Tests encapsulation and password handling methods.

# **TJ:** Хусусиятҳо: `login`, махфӣ `__password`.
# Методҳо: `check_password(p)` → True/False, `change_password(old, new)`.
# *Шарҳ:* Маҳорати инкапсуляция ва идоракунии паролро месанҷад.
# class User:
#     def __init__(self,login,password):
#         self.login=login
#         self._password=password
#     def check_password(self,p):
#         return self._password==p
            
#     def change_password(self,old,new):
#         if self._password==new:
#             self._password==old
#             return True
#         else:
#          return False
# a=User('Zafar','1122')
# print(a.check_password('1122'))
        
        
        

# ## **Задача 4 – Product / Товар / Маҳсулот**

# **RU:** Атрибуты: `name`, `price`, `quantity`.
# Метод `total_price()` → общая стоимость.
# *Объяснение:* Проверка расчёта на основе атрибутов.

# **EN:** Attributes: `name`, `price`, `quantity`.
# Method `total_price()` → total cost.
# *Explanation:* Tests calculation using attributes.

# **TJ:** Хусусиятҳо: `name`, `price`, `quantity`.
# Метод `total_price()` → арзиши умумӣ.
# *Шарҳ:* Маҳорати ҳисобкунии умумӣ бо истифода аз атрибутҳоро месанҷад.
# class Product:
#     def __init__(self,name,price,quantity):
#         self.name=name
#         self.price=price
#         self.quantity=quantity
#     def  total_price(self):
#          return self.quantity*self.price
     
#     def all(self):
#         return f'Name: {self.name} <--> Price : {self.price} <--> Quantity : {self.quantity} Summa : {self.total_price()}'
    
# a=Product('Anor',10,50)
# print(a.all())         





# ## **Задача 5 – Rectangle / Прямоугольник / Мукаммал**

# **RU:** Атрибуты: `length`, `width`.
# Методы: `area()` – площадь, `perimeter()` – периметр.
# *Объяснение:* Проверка методов вычисления площади и периметра.

# **EN:** Attributes: `length`, `width`.
# Methods: `area()` – area, `perimeter()` – perimeter.
# *Explanation:* Tests area and perimeter calculations.

# **TJ:** Хусусиятҳо: `length`, `width`.
# Методҳо: `area()` – масоҳат, `perimeter()` – периметр.
# *Шарҳ:* Маҳорати xисоб кардани масоҳат ва периметрро месанҷад.
# class Circle:
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         return 3.14*self.length*self.length
#     def perimeter(self):
#         return 2*3.14*self.length
#     def scale(self, factor):
#         self.width=self.width*factor
# c=Circle(5,3)
# print(round(c.area(),2))
# print(round(c.perimeter(),2))





# ## **Задача 6 – Car / Машина / Машина**

# **RU:** Атрибуты: `brand`, `year`.
# Метод `info()` → вывод данных.
# *Объяснение:* Проверка атрибутов и метода для вывода информации.

# **EN:** Attributes: `brand`, `year`.
# Method `info()` → print data.
# *Explanation:* Tests object attributes and information output method.

# **TJ:** Хусусиятҳо: `brand`, `year`.
# Метод `info()` → маълумотро чоп мекунад.
# *Шарҳ:* Маҳорати атрибутҳо ва чоп кардани маълумотро месанҷад.
# class Car:
#     def __init__(self,brand,year):
#         self.brand=brand
#         self.year=year
#     def info(self):
#         return f'Brand: {self.brand} Year: {self.year}'
# a=Car('BMW',2025)
# print(a.info())    



# ## **Задача 7 – Car & Bike / Машина и Велосипед / Машина ва Велосипед**

# **RU:** Классы: `Car`, `Bike`.
# Метод `move()` → вывод того, как они двигаются.
# *Объяснение:* Проверка полиморфизма и переопределения методов.

# **EN:** Classes: `Car`, `Bike`.
# Method `move()` → print how they move.
# *Explanation:* Tests polymorphism and method overriding.

# **TJ:** Синфҳо: `Car`, `Bike`.
# Метод `move()` → намоиш медиҳад, ки чӣ гуна ҳаракат мекунанд.
# *Шарҳ:* Маҳорати полиморфизм ва бознавсозии методҳоро месанҷад.
# class Transport:
#     def move(self):
#         pass
# class Car(Transport):
#     def move(self):
#         return "4 Balon kati Gaz yo bezin"
# class Bike(Transport):
#     def move(self):
#         return "2 balon kati tanho benzin"
# t1=Car()
# t2=Bike()
# print(t1.move())
# print(t2.move())



# ## **Задача 8 – Shape / Фигура / Шакл**

# **RU:** Класс `Shape`. Дочерние: `Rectangle`, `Circle`.
# Метод `area()`.
# *Объяснение:* Проверка наследования и вычисления площади для разных фигур.

# **EN:** Class `Shape`. Children: `Rectangle`, `Circle`.
# Method `area()`.
# *Explanation:* Tests inheritance and area calculation for different shapes.

# **TJ:** Синфи `Shape`. Фарзандон: `Rectangle`, `Circle`.
# Метод `area()`.
# *Шарҳ:* Маҳорати меросгирӣ ва ҳисобкунии масоҳатро месанҷад.



# ## **Задача 9 – Transport / Транспорт / Нақлиёт**

# **RU:** Класс `Transport`. Дочерние: `Plane`, `Train`.
# Метод `speed()`.
# *Объяснение:* Проверка наследования и реализации методов в дочерних классах.

# **EN:** Class `Transport`. Children: `Plane`, `Train`.
# Method `speed()`.
# *Explanation:* Tests inheritance and child class method implementation.

# **TJ:** Синфи `Transport`. Фарзандон: `Plane`, `Train`.
# Метод `speed()`.
# *Шарҳ:* Маҳорати меросгирӣ ва иҷрои методҳоро месанҷад.



# ## **Задача 10 – Book / Книга / Китоб**

# **RU:** Атрибуты: `title`, `author`.
# Создать объект и вывести данные.
# *Объяснение:* Проверка создания объекта и доступа к атрибутам.

# **EN:** Attributes: `title`, `author`.
# Create an object and print data.
# *Explanation:* Tests object creation and attribute access.

# **TJ:** Хусусиятҳо: `title`, `author`.
# Объект эҷод кунед ва маълумотро чоп кунед.
# *Шарҳ:* Маҳорати эҷоди объект ва дастрасӣ ба атрибутҳоро месанҷаd
# class Book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#     def all(self):
#         return f'Title: {self.title}   Author: {self.author}'
# a=Book(20,'Kodirov.Z')
# print(a.all())