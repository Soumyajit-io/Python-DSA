# given a number find the max of power of 2 that is smaller then x +
def po2(n): # MAKE ALL ZERO
    num =0
    while n>0:
        num = n
        n = n &n-1
    print(num)

def po22(n): # MAKE ALL ONE THEN +1 THEN ANS /2
    n = n | (n>>1)
    n = n | (n>>2)
    n = n | (n>>4)
    n = n | (n>>8)
    n = n | (n>>16)
    print((n+1)>>1)
po2(100)
po22(100)