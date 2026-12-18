# find two number which appears one time
# 1,2,1,3,2,5 --> 3,5
l = [1,2,1,3,2,5]
res = 0
for i in l :
    res = res ^i
# print(res)
temp  =res
k=0
while True:
    if (temp & 1 ==1):
        break
    k+=1
    temp = temp>>1
# print(k)
r = 0
for i in l :
    if ((i>>k)&1) ==1:
        r^=i
print(r)
print(r^res)


