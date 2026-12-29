#!/usr/bin/python3
import random
number = random.randint(-10, 10)
for i in [number]:
    if i > 0:
        print(f"{i}: is positive")
    elif i == 0:
        print(f"{i}: is zero")
    else:
        print(f"{i}: is negative")
