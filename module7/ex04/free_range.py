#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
    exit()

first = int(sys.argv[1])
second = int(sys.argv[2])
new = []

if first > second:
    print("the first number Should be smaller")
    exit()
else:
    for i in range(first,(second+1)):
        new.append(i)

print(new)