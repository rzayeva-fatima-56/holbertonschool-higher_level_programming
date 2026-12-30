#!/usr/bin/python3
for i in range(0, 100):
    Print("{}{}{}".format(i//10, i%10, ', ' if i < 99 else "\n"), end = "")
