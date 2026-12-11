ListA = [  "a",  "b",  "c",  "d",  "e", "f",  "g", "h", "i",  "j", "k", "l", "m", "n",  "o",  "p",  "q",  "r", "s", "t", "u", "v", "w", "x","y", "z",]
ListB = [  "a",  "b",  "c",  "d",  "e", "f",  "g", "h", "i",  "j", "k", "l", "m", "n",  "o",  "p",  "q",  "r", "s", "t", "u", "v", "w", "x","y", "z",]
ListC = [  "a",  "b",  "c",  "d",  "e", "f",  "g", "h", "i",  "j", "k", "l", "m", "n",  "o",  "p",  "q",  "r", "s", "t", "u", "v", "w", "x","y", "z",]
input="a"
posA=0
posB=0
posC=0
message=[
]
messagenew[]
while input !=""
    input=input("Letter: ")
    message.append(input)
    posA=(posA+1)
    if posA==25
        posA=0
        posB+=1
    if posB==25
        posB=0
        posC+=1
    index=ListA.index(input)+posA
    index=ListA.index(input)+posB
    index=ListA.index(input)+posC
    index=ListA.index(input)+posB
    index=ListA.index(input)+posA
    input=ListA[index]
    messagenew.append(input)
    print(f"position of first wheel: {posA}")
    print(f"position of first wheel: {posA}")
    print(f"position of first wheel: {posA}")
    print(f"Letters: {message}")
    print(messagenew)
    



