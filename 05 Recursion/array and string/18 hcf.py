def hcf(a,b):
    if a==0: return b
    return hcf(b%a,a)
print(hcf(10000,10001))
print(hcf(24,18))
print(hcf(240,18))