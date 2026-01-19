# # 13
# # Ro‘yxatdan faqat 5 dan katta sonlarni qaytaradigan iterator yozing.
#
#
# class GetNum:
#     def __init__(self, numbers):
#         self.index = 0
#         self.nums = []
#         for num in numbers:
#             if num > 5:
#                 self.nums.append(num)
#
#         self.end_index = len(self.nums) - 1
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.index <= self.end_index:
#             self.index += 1
#         else:
#             raise StopIteration
#         return self.nums[self.index - 1]
#
#
# numbers = [1, 6, 7, 5, 3, 9, 8]
# for i in GetNum(numbers):
#     print(i)


# Person nomli ABSTRACT class yozing.
# class ichida 4 ta attributi bo'lsin!
# 2 ta attributi private bo'lsin
# Attributlar uchun propertyda getter, setter, deleter yozing.
#
# Employee classini yozing.
# class Person classidan voris olsin.
# Employee classiga qo'shimcha 1 ta attribut qo'shing.
# Attribut private bo'lsin.
# Attribut uchun propertyda getter, setter, deleter yozing.
#
# Employee classidan 2 ta object oling.
# class objectlarida GRUD ni gettatter, setatter, delatter, hasatter funksiyalari bilan amalga oshiring.

from abc import ABC

class Person(ABC):
    def __init__(self, name, lastname, age, birth_year):
        self.__name = name
        self.lastname = lastname
        self.__age = age
        self.birth_year = birth_year

    @property
    def name (self):
        return self.__name

    @name.setter
    def name(self,value):
        self.__name = value

    @name.deleter
    def name(self):
        del self.__nam

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,value):
        self.__age = value

    @age.deleter
    def age(self):
        del self.__age



p = Person('Jalil','Jalilov',25, 2002)
p.name = 'Aziz'
print(getattr(p, "birth_year"))
print(p.__dict__)
del p.lastname
print(p.__dict__)



class Employee(Person):
    def __init__(self, name, lastname, age, birth_year, address):
        super().__init__ (name, lastname, age, birth_year)
        self.__address = address


    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self,value):
        self.__address = value

    @address.deleter
    def address(self):
        del self.__address



e1 = Employee('Aziz', 'Azizov', 25, 2005, "Tashkent")
e2 = Employee('Sardor', 'Saidov', 20, 2004, "Fergana")


e2.name = 'sobir'
print(e2.name)
print(e2.__dict__)
print(f"1-xodim: {e1.name}")
print(f"2-xodim: {e2.name}")


if hasattr(e1, 'name'):
    print(f"Ism: {getattr(e1, 'name')}")
setattr(e1, 'age', 26)
print(f"Yangi yosh: {getattr(e1, 'age')}")
if hasattr(e2, 'address'):
    delattr(e2, 'address')
    print(f"{e2.name} ning 'address' attributi o'chirildi.")





