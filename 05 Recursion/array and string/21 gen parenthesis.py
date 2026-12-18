class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        def helper(s, op,cl,ans,n):
            if op ==n and cl == n:
                ans.append(s)
            if op< n : helper(s+"(",op+1,cl,ans,n)
            if cl< op: helper(s+")",op,cl+1,ans,n)

        ans = []
        helper("",0,0,ans,n)
        return ans