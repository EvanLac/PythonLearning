#****************************************************************************
#String methods
# name = "Evan Lacroix"
# print(len(name))
# print(name.find("n"))
# print(name.capitalize())
# print(name.upper())
# print(name.lower())
# print(name.isdigit())
# print(name.isalpha())
# print(name.count("a"))
# print(name.replace("a", "t"))
# print(name * 4)
#****************************************************************************
#type casting

# x = 1
# y = 2.0
# z = "3"

# x= str(x)
# y = str(y)
# z = str(z)

# print(x)
# print(y)
# print(z * 3)
#****************************************************************************
name = input("What is your name?: ")
age = int(input("What is your age?: "))
height = float(input("How tall are you?: "))


print("Hello " + name)
print(f"You are {age} " "years old")
print(f"You are {height} " + "cm tall")
#****************************************************************************
#math functions
# import math

# pi = 3.14
# x = 1
# y = 2
# z = 3

# print(round(pi))
# print(math.ceil(pi))
# print(math.floor(pi))
# print(abs(pi))
# print(pow(pi, 2))
# print(math.sqrt(pi))
# print(max(x, y ,z))
# print(min(x, y ,z))
#****************************************************************************
#String slicing = create a substring by extracting elements frtom another string
# indexing[] or slice()
# [start:stop:step], start: select your starting index, stop: select the stopping index and
# step: print every second letter or whatever value you set it o


# name = "Evan Lacroix"
#
#
# first_name = name[:4]
# last_name = name[5:]
# funky_name = name[0:12:2]
# reversed_name = name[::-1]
#
# print(reversed_name)

# website1 = "http://google.com"
# website2 = "http://wikipedia.com"
# slice = slice(7,-4)
#
# print(website1[slice])
# print(website2[slice])
#****************************************************************************
# if statements

# age = int(input("What is your age?: "))
# if age == 100:
#     print("You are a century old 💀")
# elif age >= 18:
#      print("You are an adult!")
#
# elif age < 0:
#     print("you haven't been born yet 🤨")
# else:
#     print("you are a kid 😢")
#****************************************************************************
#logical operators
#
# temp = int(input("What is the temperature outside?: "))
#
# if not(temp >= 0 and temp <= 30):
#     print("its too cold")
#     print("stay inside")
# elif not(temp < 0 or temp > 30):
#     print("it is nice out today")
#
#****************************************************************************
#while loops
#
# name = None
#
# while not name:
#     name = input("Enter your name: ")
#
# print("Hello: " + name)
#****************************************************************************
#for loops

# import time

# for i in range(10):
#     print(i + 1)

# for i in range(50, 100 + 1, 2):
#     print(i)

# for i in "Evan Lacroix":
#     print(i)

#
# for seconds in range(10, 0, - 1):
#     print(seconds)
#     time.sleep(1)
# print("Happy new year!")
#****************************************************************************
#nested loops

# rows = int(input("How many rows?: "))
# columns = int(input("How many columns?: "))
# symbol = input("Enter a symbol to use: ")
#
# for i in range(rows):
#     for j in range(columns):
#         print(symbol, end="")
#  print()
#****************************************************************************
#Loop control

# while True:
# #     name = input("Enter your name: ")
# #     if name != "":
# #         break

# phone_number = "123-456-7890"

# for i in phone_number:
#     if i == "-":
#         continue
#     print(i, end="")

# for i in range(1, 21):      #pass acts as a place holder of some sort
#     if i == 13:
#         pass
#     else:
#         print(i)
#****************************************************************************
#lists

# food = ["pizza", "hamburger", "hotdog", "spaghetti","pudding"]

# food.append("ice cream")
# food.remove("hotdog")
# food.pop()
# food.insert(0, "cake")
# food.sort()
# food.clear()

# for x in food:
#     print(x)
#****************************************************************************
#2d lists

# drinks = ["coffee", "soda", "tea"]
# dinner = ["pizza", "hamburger", "hotdog"]
# dessert = ["cake", "ice cream"]
#
# food = [drinks,dinner,dessert]
#
# print(food[1][2])
#****************************************************************************
#tuples

# student = ("Evan", "19", "male")
#
# print(student.count("Evan"))
# print(student.index("male"))
#
# for x in student:
#     print(x)
#
# if "Evan" in student:
#     print("Evan is here!")
#****************************************************************************
#set: a collection which is unordered, unindexed. No duplicate values

# utensils = {"spoon", "fork", "knife"}
# dishes = {"bowl", "plate", "cup", "knife"}

# utensils.add("napkin")
# utensils.remove("fork")
# utensils.clear()
# dishes.update(utensils)
# dinner_table = utensils.union(dishes)

# print(dishes.difference(utensils))
# print(utensils.intersection(dishes))


# for x in dinner_table:
#     print(x)
#****************************************************************************
# dictionary
#
# capitals = {"USA": "Washington DC",
#             "India": "New Dehli",
#             "China": "Beijing",
#             "Russia": "Moscow"}

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Las Vegas"})
# capitals.pop("China")
# # capitals.clear()

# print(capitals["Russia"])
# print(capitals.get("Germany"))
# print(capitals.keys())
# print(capitals.values
# print(capitals.items())

# for key, value in capitals.items():
#     print(key, value)
#****************************************************************************
# index operator[] gives access to a sequence's element (str,list,tuples)

# name = "evan Lacroix!"

# # if(name[0].islower()):
# #     name = name.capitalize()

# first_name = name[:4].upper()
# last_name = name[4:].lower()
# last_character = name[-1]

# print(first_name)
# print(last_name)
# print(last_character)
#****************************************************************************
#Functions

# def hello(first_name, last_name, age):
#     print("Hello " + first_name + " " + last_name)
#     print("You are: " + str(age) + " " + "years old")
#     print("Have a nice day!")
#
#
# hello("Evan", "Lacroix", 19)

#****************************************************************************
#return satement: functions send Pythin values/objects back to the caller

# def multiply(number1, number2):
#     return number1 * number2
#
# x = multiply(6, 8)
# print(x)
#****************************************************************************
# keyword arguments: arguments preceded by an identifier. The order of the arguments does not matter

# def hello(first, middle,last ):
#      print("Hello " + first + " " + middle + " " + last)
#
# hello( middle="Dude", last= "Lacroix", first= "Evan")

#****************************************************************************
# Nested function calls= function calls inside other function calls

# num = input("Enter a whole positive number: ")
# num = float(num)
# num = abs(num)
# num = round(num)
# print(num)

# print(round(abs(float(input("Enter a whole positive number: ")))))
#****************************************************************************
# scope: region that a variable is recognized
# like local or instance variables in java (maybe like private, public, protected?)

# name = "Evan" #Global scope (available inside & outside functions)
#
# def display_name():
#     name = "Lacroix" #Local scope (available only inside the function)
#     print(name)
#
#
# display_name()
# print(name)
#****************************************************************************
# *args = parameter that will pack all arguments into a tuple
# can name it whatever we want but needs the * in front

# def add(*args):
#     sum = 0
#     args = list(args)
#     args[0] = 0
#     for i in args:
#         sum += i
#     return sum
#
# print(add(1,2,3,4,5,6))
#****************************************************************************
# **kwargs: parameter that will pack all arguments into a dictionary
# accepts a varying amount of keyword aguments
#can be named whatever you want just need the ** infront

# def hello(**kwargs):
#    # print("Hello " + kwargs['first'] + " " + kwargs['last'] )
#    print("Hello", end= " ")
#    for key,value in kwargs.items():
#        print(value, end= " ")
#
#
# hello(title = "Mister",first= "Evan", middle="Dude", last="Lacroix")
#****************************************************************************
#str.format() = optional method that gives users more control when displaying output

# animal = "cow"
# item = "moon"
#
# # print(f"The {animal} jumped over the {item}")
# # print("The {} jumped over the {}".format(animal,item))
# # print("The {0} jumped over the {1}".format(animal,item)) #positional argument
# # print("The {item} jumped over the {animal}".format(animal="cow",item="moon")) #keyword argument
#
# text = "The {} jumped over the {}"
# print(text.format(animal,item))

#
# name = "Evan"
#
# print("hello, my name is {}".format(name))
# print("hello, my name is {:10}. Nice to meet you".format(name))
# print("hello, my name is {:<10}. Nice to meet you".format(name))
# print("hello, my name is {:>10}. Nice to meet you".format(name))
# print("hello, my name is {:^10}. Nice to meet you".format(name))

# number = 1000
#
# print("The number pi is {:.2f}".format(number))
# print("The number pi is {:,}".format(number))
# print("The number pi is {:b}".format(number))
# print("The number pi is {:0}".format(number))
# print("The number pi is {:x}".format(number))
# print("The number pi is {:X}".format(number))
# print("The number pi is {:e}".format(number))
#****************************************************************************
#random module

# import random
#
# x = random.randint(1,6)
# y = random.random()
#
# myList = ['rock', 'paper', 'scissors']
# z = random.choice(myList)
#
# cards = [1,2,3,4,5,6,7,8,9, "J", "Q", "K", "A"]
#
# random.shuffle(cards)
#
# print(cards)
#****************************************************************************
# exceptions

# try:
#     numerator = int(input("Enter a number to divide: "))
#     denominator =  int(input("Enter a number to divide by: "))
#     result = numerator / denominator
#
# except ZeroDivisionError as e:
#     print(e)
#     print("You can't divide by zero dummy 😠")
# except ValueError as e:
#     print(e)
#     print("Only enter numbers please 🙏 ")
# except Exception as e:
#     print(e)
#     print("something went wrong 😔")
# else:
#     print(result)
# finally:
#     print("This will always execute")

#****************************************************************************
# import os (file ditection)
# import os
#
# path = "C:\\Users\wazss\\Desktop\\folder"
#
# if os.path.exists(path):
#     print("That location exists")
#     if os.path.isfile(path):
#         print("That is a file")
#     elif os.path.isdir(path):
#         print("that is a directory")
# else:
#     print("that location doesn't exist!")
#****************************************************************************
#Reading a file

# try:
#     with open('text.txt') as file:
#         print(file.read())
# except FileNotFoundError:
#     print("That file was not found :(")
#****************************************************************************
# writing files
#
# text = "Have a nice day! See ya"
# with open('test.txt', 'a') as file:
#     file.write(text)
#****************************************************************************
#copying files
#copyfile() = copies contents of a file
#copy() = copy file() + premission mode + destination can be a directory
# copy2() = copy() + copies metadata (file's creation and modification times)

# import shutil
#
# shutil.copyfile("test.txt", 'C:\\Users\\wazss\\Desktop\\copy.txt') #src, dst
#****************************************************************************
#moving files

# import os
#
# source = "folder"
# destination = "C:\\Users\\wazss\\Desktop\\folder"
#
# try:
#     if os.path.exists(destination):
#         print("File already exist")
#     else:
#         os.replace(source, destination)
#         print(source + "was moved")
# except FileNotFoundError:
#     print(source +" was not found")
#****************************************************************************
#deleting files
# path = "folder"
# import os
# import shutil
#
# try:
#     # os.remove(path)
#     # os.rmdir(path)
#     shutil.rmtree(path)
# except FileNotFoundError:
#     print("That file was not found")
# except PermissionError:
#     print("You do not have premission to delete that ")
# except OSError:
#     print("you cannot delete that using that function")
# else:
#     print(path +" was deleted")
#****************************************************************************
#modules: file containing python code. may contain functions etc
# import messages
# import messages as msg
# from messages import hello, bye
# hello()
# bye()
# help("modules")
#****************************************************************************
# from car import Car
#
# car_1 = Car("Chevy", "Corvette", 2023, "purple")
# car_2 = Car("Ford", "Mustang", 2022, "red")
#
# # Car.wheels = 2
#
# print(car_1.wheels)
# print(car_2.wheels)
#****************************************************************************
#Method overriding

# class Animal:
#     def eat(self):
#         print("This animal is eating")
#
# class Rabbit(Animal):
#     def eat(self):
#         print("This rabbit is eating a carrot")
#
#
# rabbit = Rabbit()
# rabbit.eat()
#****************************************************************************
#Method chaining: call multiple methods sequentially

# class Car:
#
#     def turn_on(self):
#         print("You start the engine")
#         return self
#
#     def drive(self):
#         print("You drive the car")
#         return self
#
#     def brake(self):
#         print("You step on the brakes")
#         return self
#
#     def turn_off(self):
#         print("You turn off the engine")
#         return self
#
# car = Car()
#
# # car.turn_on().drive()
# car.brake().turn_off()
# car.turn_on().drive().brake().turn_off()
#****************************************************************************
#super() function = used to give access to the methods of a parent class

# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
#
# class Square(Rectangle):
#
#     def __init__(self,length,width):
#         super().__init__(length, width)
#
#     def area(self):
#         return self.length*self.width
#
#
# class Cube(Rectangle):
#
#     def __init__(self,length, width, height):
#         super().__init__(length, width)
#         self.height = height
#
#     def volume(self):
#         return self.length*self.width*self.height
#
#
#
# square = Square(3, 3)
# cube = Cube(3, 3, 3)
#
# print(square.area())
#
# print(cube.volume())
#****************************************************************************
#Objects as arguments

# class Car:
#
#     color = None
#
#
# class Motorcycle:
#
#     color = None
#
# def change_color(vehicle,color):
#
#     vehicle.color = color
#
# car_1 = Car()
# car_2 = Car()
# car_3 = Car()
#
# bike_1 = Motorcycle()
#
# change_color(car_1, "red")
# change_color(car_2, "purple")
# change_color(car_3, "green")
# change_color(bike_1, "white")
#
# print(car_1.color)
# print(car_2.color)
# print(car_3.color)
# print(bike_1.color)
#****************************************************************************
# duck typing = concept where the class of an object is less important than the methods/attributes
#               class type is not checked if minimum methods/attributes are present
#               “If it walks like a duck, and it quacks like a duck, then it must be a duck.”

# class Duck:
#
#     def walk(self):
#         print("This duck is walking")
#
#     def talk(self):
#         print("This duck is qwuacking")
#
# class Chicken:
#
#     def walk(self):
#         print("this chicken is walking")
#
#     def talk(self):
#         print("this chicken is clucking")
#
# class Person:
#
#     def catch(self, duck):
#         duck.walk()
#         duck.talk()
#         print("You caught the critter!")
#
# duck = Duck()
# chicken = Chicken()
# person = Person()
#
# person.catch(chicken)
#****************************************************************************
#walrus operator :=

#assignment expression aka walrus operator
#assigns values to variables as part of a larger expression

# foods = list()
# while True:
#     food = input("What food do you like?: ")
#     if food == "quit":
#         break
#     foods.append(food)

# foods = list()
# while food := input("What food do you like?: ") != "quit":
#     foods.append(food)
#****************************************************************************
#List comprehensions : a way to create a list with less syntax
#list = [1.expression, 2. for item 3. in iterable]
#list = [expression for item in iterable if conditional]
#list = [expression if/else for item in iterable]

# squares = []
# for i in range(1,11):
#     squares.append(i * i)
# print(squares)
#
# squares = [i * i for i in range(1,11)]
# print(squares)
#
# students = [100, 90, 80, 70, 60, 50, 40, 30, 0]
#
# # passed_students = list(filter(lambda x: x >= 60, students))
#
# # passed_students = [i for i in students if i >= 60]
# passed_students = [i if i >= 60 else "Failed" for i in students ]
#
# print(passed_students)
#****************************************************************************
# dictionary comprehension = create dictionaries using an expression
# can replace for loops and certain lambda functions

# dictionary = {key: expression for (key,value) in iterable}
# dictionary = {key: expression for (key,value) in iterable if conditional}
# dictionary = {key: (if/else) for (key,value) in iterable}
# dictionary = {key: function(value) for (key,value) in iterable}

# cities_in_F = {"New York": 32, "Boston": 75, "Los Angeles": 100, "Chicago": 50}
#
# cities_in_C = {key: round((value-32)*(5/9)) for (key, value) in cities_in_F.items()}
# print(cities_in_C)

#-----------------------------------------------------------------------------------------

# weather = {"New York": "snowing", "Boston": "sunny", "Los Angeles": "sunny", "Chicago": "cloudy"}
#
# sunny_weather = {key: value for (key,value) in weather.items() if value == "sunny"}
#
# print(sunny_weather)
#-----------------------------------------------------------------------------------------
# cities = {"New York": 32, "Boston": 75, "Los Angeles": 100, "Chicago": 50}
# desc_cities = {key: ("warm" if value >= 40 else "cold") for (key,value) in cities.items()}
#
# print(desc_cities)
#-----------------------------------------------------------------------------------------
# def check_temp(value):
#     if value >= 70:
#         return "hot"
#     elif 69>= value >= 40:
#         return "warm"
#     else:
#         return "cold"
#
#
# cities = {"New York": 32, "Boston": 75, "Los Angeles": 100, "Chicago": 50}
# desc_cities = {key: check_temp(value) for (key,value) in cities.items()}
# print(desc_cities)
#****************************************************************************
# zip (*iterables) = aggregate elements from two or more iterables (list, tuples, sets, etc)
# creates a zip object with paired elements stored in tuples for each element within our zip object

# usernames = ["Dude", "Bro", "Mister"]
# passwords = ("p@ssword", "abc123", "guest")
# login_date = ["1/1/2023", "1/2/2023", "1/3/2023"]


# users = zip(usernames, passwords)
#
# for i in users:
#     print(i)

# users = dict(zip(usernames, passwords))
# print(type(users))
#
# for key, value in users.items():
#     print(key + " : " + value)

# users = zip(usernames, passwords, login_date)
#
# for i in users:
#     print(i)
#****************************************************************************
# importance of if __name__ = __main__

# if _name_ == '__main__'


# y tho?
# 1. Module can be run as a standalone program
# 2. Module can be imported and used by other modules

#  Python interpreter sets "special variables", one of which is _name_
#  Python will assign the _name_ variable a value of '__main__' if it's
#  the initial module being run
#****************************************************************************
#multi threading
# thread =  a flow of execution. Like a separate order of instructions.
#                  However, each thread takes a turn running to achieve concurrency
#                  GIL = (global interpreter lock),
#                  allows only one thread to hold the control of the Python interpreter at any one time

# cpu bound = program/task spends most of it's time waiting for internal events (CPU intensive)
#             use multiprocessing

# io bound = program/task spends most of it's time waiting for external events (user input, web scraping)
#            use multithreading
#
# import threading
# import time
#
# def eat_breakfast():
#     time.sleep(3)
#     print("You ate breakfast")
#
#
# def drink_coffe():
#     time.sleep(4)
#     print("You drank coffe")
#
# def study():
#     time.sleep(5)
#     print("You finished studying")
#
#
# x = threading.Thread(target=eat_breakfast, args=())
# x.start()
#
# y = threading.Thread(target=drink_coffe, args=())
# y.start()
#
# z = threading.Thread(target=study, args=())
# z.start()
#
# x.join()
# y.join()
# z.join()
#
# # eat_breakfast()
# # drink_coffe()
# # study()
#
# print(threading.active_count())
# print(threading.enumerate())
# print(time.perf_counter())
#****************************************************************************
# daemon thread = a thread that runs in the background, not important for program to run
#                 your program will not wait for daemon threads to complete before exiting
#                 non-daemon threads cannot normally be killed, stay alive until task is complete
#
#                 ex. background tasks, garbage collection, waiting for input, long running processes
#
# import threading
# import time
#
# def timer():
#     print()
#     count = 0
#     while True:
#         time.sleep(1)
#         count += 1
#         print("Logged in for: ", count, "Seconds")
#
# x = threading.Thread(target=timer, daemon= True)
# x.start()
#
# # x.setDaemon(True)
# # print(x.isDaemon())
# answer = input("Do you wish to exit?")
#****************************************************************************
# multiprocessing = running tasks in parallel on different cpu cores, bypasses GIL used for threading
#                   multiprocessing = better for cpu bound tasks (heavy cpu usage)
#                   multithreading = better for io bound tasks (waiting around)

# from multiprocessing import Process, cpu_count
# import time
#
#
# def counter(num):
#     count = 0
#     while count < num:
#         count += 1
#
#
# def main():
#
#     a = Process(target=counter, args=(2500000000,))
#     b = Process(target=counter, args=(2500000000,))
#     c = Process(target=counter, args=(2500000000,))
#     d = Process(target=counter, args=(2500000000,))
#
#     a.start()
#     b.start()
#     c.start()
#     d.start()
#
#
#     a.join()
#     b.join()
#     c.join()
#     d.join()
#
#     print("Finshed in:", time.perf_counter(), "seconds")
#

# if __name__ == '__main__':
#     main()
#****************************************************************************
# Python pip
# **************************************************************
#       pip = package manager for packages and modules from Python Package Index
#
#       included for Python versions 3.4+
#       open command prompt
#
#       help:                                          pip
#       check:                                       pip --version
#       update:                                     pip install --upgrade pip
#       installed packages:                pip list
#       check outdated packages:    pip list --outdated
#       update a package:                  pip install "package name" --upgrade
#       install a package:                    pip install "package name"
#
# **************************************************************



