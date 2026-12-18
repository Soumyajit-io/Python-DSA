# generate all bianry string of len n 
# n = 2
# 00
# 01
# 10
# 11

def gen(ans , temp, n):
    if len(temp)==n:
        ans.append(temp)
        return
    gen(ans,temp+"0",n)
    gen(ans,temp+"1",n)
ans = []


def genWIthoutConsecutive1(ans , temp, n):
    if len(temp)==n:
        ans.append(temp)
        return
    
    genWIthoutConsecutive1(ans,temp+"0",n)
    # print(temp)
    if len(temp)==0: genWIthoutConsecutive1(ans,temp+"1",n)
    elif temp[-1]!='1' :
        genWIthoutConsecutive1(ans,temp+"1",n)
ans = []

genWIthoutConsecutive1(ans,"",4)
print(ans)