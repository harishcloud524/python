
# Common concepts in Python
#--------------------------
# print Example: print("Hello, World!")
# Comments: # for single-line comments, ''' ''' or """ """ for multi-line comments Example: # This is a comment
# Variables and Constants Example: x = 10, PI = 3.14
# Data Types: int, float, str, list, tuple, dict, set, bool, None Example: x = 10, name = "Harish", numbers = [1, 2, 3]
# Operators: +, -, *, /, %, **, //, ==, !=, >, <, >=, <=, and, or, not Example: x = 10 + 5, y = x > 5
# Date and Time: datetime module Example: from datetime import datetime, now = datetime.now()
# Control Flow: if, elif, else, for, while Example: if x > 0: print("Positive")
# Loops: for, while Example: for i in range(5): print(i)
# Iterators: iter, next Example: it = iter([1, 2, 3]); print(next(it))
# Packages: import, from ... import Example: import math, from math import sqrt
# API Requests: requests module Example: import requests, response = requests.get("https://api.example.com")
# JSON: json module Example: import json, data = '{"name": "Harish"}', parsed = json.loads(data)
# File Handling: open, read, write, close Example: with open("file.txt", "r") as f: content = f.read()
# Functions: def, return Example: def add(a, b): return a + b
# Classes and Objects: class, __init__, self Example: class Person: def __init__(self, name): self.name = name
# Exception Handling: try, except, finally, raise Example: try: x = 1/0 except ZeroDivisionError: print("Error")
# Modules and Packages: import, from ... import Example: import math, from math import sqrt
# File Handling: open, read, write, close Example: with open("file.txt", "r") as f: content = f.read()                              
# Decorators: @decorator Example: @staticmethod
# Generators: yield Example: def gen(): for i in range(5): yield i
# List Comprehensions: [expression for item in iterable if condition] Example: squares = [x**2 for x in range(5)]
# Lambda Functions: lambda arguments: expression Example: add = lambda a, b: a + b
# Context Managers: with statement Example: with open("file.txt", "r") as f: content = f.read()
#--------------------------
