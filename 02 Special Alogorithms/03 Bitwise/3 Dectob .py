def btoD(n):
    res =""
    while(n>0):
        if n%2==0:
            res = "0" + res
        else:
            res = "1" + res
        n = n>>1
    return res

print(btoD(13))