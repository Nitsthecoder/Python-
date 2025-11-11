import os
import random

def clrscr():
    os.system('cls')

a = [[],[],[]]


a[0] = " +  + "
a[1] = "+    +"
a[2] = " +  + "

k = 1



def right1():
    k = 1
    for k in range(1,30):
        for i in range(0,3):
            for j in range(0,k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

    
    for k in range(1,15):
        for l in range(0,k):
            print("")
        for i in range(0,3):
            for j in range(0,30-2*k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

def down1():
    k = 1
    for k in range(1,30):
        for i in range(0,3):
            for j in range(0,30-k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

    k = 1
    for k in range(1,10):
        for j in range(0,k):
            print(" ")
        for i in range(0,3):
            print(f"{a[i]}")
        n = 3
        while n < 1500000:
            n = n+1
        clrscr()

def diag1():
    k = 1
    for k in range(0,10):
        for j in range(0,10-k):
            print(" ")
        for i in range(0,3):
            print(f"{a[i]}")
        n = 3
        while n < 1500000:
            n = n+1
        clrscr()

    for k in range(1,15):
        for l in range(0,k):
            print("")
        for i in range(0,3):
            for j in range(0,2*k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

def diag2():
    k = 1
    for k in range(1,15):
        for l in range(0,15-k):
            print("")
        for i in range(0,3):
            for j in range(0,30-2*k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

    for k in range(1,15):
        for l in range(0,k):
            print("")
        for i in range(0,3):
            for j in range(0,30-2*k):
                print(" ", end = "")
            print(f"{a[i]}")
            n = 3
        while n < 700000:
            n = n+1
        clrscr()

c = [ right1(), down1(), diag1(), diag2()]

while True:
    random.choices(c) #i know i didn't use my brain to code this, and it looks bad but it's a work in progress