import random

c = ["rock", "paper" , "scissors"]

comp = random.choice(c)
pl = ""
while pl not in c:
    pl = input("rock, paper or scissors?")
    if pl not in c:
        print("invalid input")
print (comp)

l =[comp,pl]
combi = [ ["rock", "scissors"], ["paper", "rock"], ["scissors", "paper"]]
w = [pl,comp]

if l in combi:
    print("loser")
elif w in combi:
    print("winner")
elif comp == pl:
    print("tie")
else:
    print("something went wrong") #this was fun to code, but it's small and simple too, i'm just uploading these 
                                  #because i have something else coming up on friday and might not be able to attend your test
                                  