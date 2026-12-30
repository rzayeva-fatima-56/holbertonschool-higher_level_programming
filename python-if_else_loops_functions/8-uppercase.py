#!/usr/bin/python3
def uppercase(c):
    result = ""
    for i in range(0, len(c)):
        s = c[i]
        if(s >= 'a' and s <= 'z'):
            s = chr(ord(s) - (ord('a') - ord('A')))
            result += s
    print("{}".format(result))

