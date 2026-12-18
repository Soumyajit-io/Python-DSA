def ispalindrome(s,i,j):
    if i>j: return True
    if s[i]!=s[j]: return False
    else:
        return ispalindrome(s,i+1,j-1)

s = ""
print(ispalindrome(s,0,len(s)-1))