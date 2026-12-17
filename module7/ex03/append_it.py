#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
    exit()

for i in range(1,len(sys.argv)):
    if sys.argv[i].find("ism", len(sys.argv[i]) - 3) == -1:
        sys.argv[i] += "ism"
        print(sys.argv[i])

