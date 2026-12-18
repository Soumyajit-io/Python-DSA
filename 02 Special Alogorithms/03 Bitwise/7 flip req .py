# minimum number of flips required to convert a number to an another number 
def con(x,y):
    res = x ^ y
    print(bin(res))
    count =0
    while(res>0):
        count+=1
        res = res & res-1
    print(count)

con(23,32)