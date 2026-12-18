# 1011011 ->0100100

def flip(n):
    m= n
    n = n | (n>>1)
    n = n | (n>>2)
    n = n | (n>>4)
    n = n | (n>>8)
    n = n | (n>>16)
    print(bin(m^n))

flip(0b1011011)