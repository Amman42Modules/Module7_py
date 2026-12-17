#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
    exit()

count = 0

for i in sys.argv:
    for j in i:
        if j == "z":
            count = count+1

if count == 0:
    print("none")
else:
    print("z" * count)            
