def btoD(s):
    n = len(s)
    res = 0
    for i in range (n-1,-1,-1):
        ch = int(s[i])
        res+=ch*1 << (n-i-1)
    return res 


print(btoD("001100"))