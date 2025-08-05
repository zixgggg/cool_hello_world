#!/usr/bin/python3
import time
import random
b=["h","e","l","o","w","r","d"]
c=""
def a(x,y,f):
    for i in range(100):
        #print(x,end="")
        #print(random.choice(y),end="\r",flush=True)
        k=random.choice(y)
        z=f"{x+k}"
        print(z,end="\r",flush=True)        
        time.sleep(0.01)
    print(x+f,end="\r",flush=True)
d="hello world"
for i in d:
    a(c,b,i)
    c=c+i
print()
