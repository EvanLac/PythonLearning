#functions to variables
#
# def hello():
#     print("Hello")


# hi = hello
# hello()
# hi()

# say = print
# say("Whoah! This is cool :)")
#****************************************************************************
# Higher Order Functions = a function that either: 1. accepts a function as an argument
#or 2. return a function

#first part

# def loud(text):
#     return text.upper()
#
# def quiet(text):
#     return text.lower()
#
# def hello(func):
#     text = func("Hello")
#     print(text)
#
# hello(quiet)
# hello(loud)

#second part
# def divisor(x):
#     def dividend(y):
#         return y / x
#     return dividend
#
# divide = divisor(2)
# print(divide(10))
#****************************************************************************
# lamba function = function written in 1 line using lamba keyword
# accepts any number of arguments, but only has one expression.
#lamba parameters:expression
#shortcut. useful if needed for a short amount of time, throw away


# double = lambda x:x * 2
# multiply = lambda x, y:x * y
# add = lambda x, y, z:x + y + z
# full_name = lambda first_name, last_name: first_name +" "+ last_name
# age_check = lambda age:True if age >=18 else False
#
# print(age_check(20))
#****************************************************************************
#sort() method = used with lists
#sort() function = used with iterables

#Level 1 difficulty
# students = ("squidward", "Spongebob", "Patrick", "Mr. Krabs")
#
# # students.sort(reverse=True)
# sorted_students = sorted(students, reverse=True)
# for i in sorted_students:
#     print(i)

#level 2 difficulty

# students = [("Squidward", "F", 60),
#             ("Sandy", "A", 33),
#             ("Patrick", "D", 30),
#             ("Spondgebob", "B", 20),
#             ("Mr.Krabs", "C", 78)]
#
# # grade = lambda grades:grades[1]
# age = lambda ages:ages[2]
#
# students.sort(key=age, reverse=True)
#
# for i in students:
#     print(i)

#level 3?

# students = (("Squidward", "F", 60),
#             ("Sandy", "A", 33),
#             ("Patrick", "D", 30),
#             ("Spondgebob", "B", 20),
#             ("Mr.Krabs", "C", 78))
#
# # grade = lambda grades:grades[1]
# age = lambda ages:ages[2]
#
# # students.sort(key=age, reverse=True)
# sorted_students = sorted(students, key=age, reverse=True   )
#
# for i in sorted_students:
#     print(i)
#****************************************************************************
# map() = applies a function to each item in an iterable (list, tuple, etc.)

#map(function, iterable)

# store = [("shirt", 20.00),
#          ("pants", 25.00),
#          ("jacket", 50.00),
#          ("socks", 10.00),]
#
# to_euros = lambda data: (data[0], data[1]* 0.69)
# to_dollars = lambda data: (data[0], data[1]/ 0.69)
#
# store_euros = list(map(to_euros, store))
# store_dollars = list(map(to_dollars, store))
#
# for i in store_dollars:
#     print(i)
#****************************************************************************
# filter() = creates a collection of elements from an iterable for which a function returns
# filter(function, iterable

# friends = [("Rachel", 19),
#          ("Monica", 18),
#          ("Phoebe", 17),
#          ("Joey", 16),
#          ("Chandler", 21),
#          ("Ross", 20),]
#
# age = lambda data:data[1] >=19
#
# drinking_buddies = list(filter(age, friends))
#
# for i in drinking_buddies:
#     print(i)
#****************************************************************************
# reduce() = apply a function to an iterable and reduce it to a single cumulative value.
#preforms function on first two elements amd repeats precess until 1 value remains

#reduce(function, iterable)
# import functools
#
# # letters = ["H", "E", "L", "L", "O"]
# # word = functools.reduce(lambda x, y:x + y,letters)
# # print(word)
#
# factorial = [5,4,3,2,1]
# result = functools.reduce(lambda x, y:x * y, factorial)
# print(result)
#****************************************************************************
#time module

import time

# print(time.ctime(1000000))  # convert a time expressed in seconds since epoch to a readable string
#                        #epoch = when your computer thinks time began (reference point)

# print(time.time()) # return current seconds since epoch
# print(time.ctime(time.time()))
# time_object = time.localtime()

# time_object = time.gmtime()
# print(time_object)
#-----------------------------------------------------------------------------------------
# local_time = time.strftime("%B %d %Y %H:%M:%S ", time_object)
# print(local_time)
#-----------------------------------------------------------------------------------------
# time_string = "20 april, 2020"
# time_object = time.strptime(time_string, "%d %B, %Y")
# print(time_object)
#-----------------------------------------------------------------------------------------
# #(year, month, day, hours, minutes, secs, #day of the week, #day of the year, dst)
# time_tuple = (2020, 4, 20, 4, 20, 0, 0 , 0, 0)
# time_string = time.asctime(time_tuple)
# print(time_string)
# #-----------------------------------------------------------------------------------------
# #(year, month, day, hours, minutes, secs, #day of the week, #day of the year, dst)
# time_tuple = (2020, 4, 20, 4, 20, 0, 0 , 0, 0)
# time_string = time.mktime(time_tuple)
# print(time_string)
#****************************************************************************