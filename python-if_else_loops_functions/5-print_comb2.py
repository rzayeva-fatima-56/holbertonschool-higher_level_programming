#!/usr/bin/python3
for i in range(0, 100):
    if(i == 99):
        print("{}".format(i))
    elif i >= 10:
        print("{}, ".format(i), end = "")
    else:
        print("0{}, ".format(i), end = "")
