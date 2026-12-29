#!/usr/bin/python3
def remove_char_at(str, n):
    nev = ""
    for i in range(len(str)):
        if i != n:
            nev = nev + str[i]
    return nev
