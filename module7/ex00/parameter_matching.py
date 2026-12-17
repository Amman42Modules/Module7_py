#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
    exit()

userin = input("What was the parameter? ")

if userin == sys.argv[1]:
    print("Good job!")
else:
    print("Nope, sorry...")