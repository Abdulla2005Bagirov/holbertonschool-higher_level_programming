#!/usr/bin/python3
def fizzbuzz():
    for i in range(1, 101):
        word = "Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0)
        print(word or i, end=" ")
