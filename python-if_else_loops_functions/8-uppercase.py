#!/usr/bin/python3
def uppercase(str):
    for c in str:
        code = ord(c)
        if code >= ord("a") and code <= ord("z"):
            code -= 32
        print("{}".format(chr(code)), end="")
    print("{}".format(""))
