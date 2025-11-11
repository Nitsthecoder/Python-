import array as arr

print("pascals triangle")
n = int(input("enter rows:"))
d = n
if n > 1000:
    print(f"i'm not as jobbless as you, use a calculator to solve whatever it is and leave me alone")
    n = 3
    d = 0
elif n < 2 & n > 0:
    n = 3
elif n <= -1:
    print("stupid, run the program again")
    n = 3

a=[[1],[1,1],[]] 

for i in range(2,n):
    a[i].append(1)
    for j in range (1,i):
        k = a[i-1][j-1] + a[i-1][j]
        a[i].append(k)
    a[i].append(1)
    a.append([])

for i in range(0,d):
    print(f"\nrow {i+1}:")
    print(f"{a[i]}\n") #ik this is pretty simple, i did this a long time ago,
    #because i was bored also all my programs are in my computer so this should suffice for now
