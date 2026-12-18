# Given an array of distinct integers candidates and a target integer target, return a list of all unique combinations of candidates where the chosen numbers sum to target. You may return the combinations in any order.


class Solution(object):
    def combinationSum(self, candidates, target):
        def helper(c,tar,temp,idx,ans):
            if tar==0:
                ans.append(temp[:])
                return
            elif tar<0:
                return
            elif len(c)==idx: return  
            temp.append(c[idx])
            helper(c,tar-c[idx],temp,idx,ans)
            temp.pop()
            helper(c,tar,temp,idx+1,ans)
        ans = []
        helper(candidates,target,[],0,ans)
        return ans