from os import *
from sys import *
from collections import *
from math import *
def remove(st,n):
    print("value:",n)
    if n==0:
        print("i am called")
        if len(st)==0: return
        st.pop()
        return
    x =st.pop() 
    remove(st,n-1)
    st.append(x)
    

def deleteMiddle(inputStack, N):
    if len(inputStack) == 0:
        print("EMPTY STACK")
    remove(inputStack,(N)//2)
    return inputStack
print(deleteMiddle([1,2,3,4],3))