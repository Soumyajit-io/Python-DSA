def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        st = []
        ans = 0
        idx = 0
        n = len(heights)
        for i in range(0,n):
            while st and heights[st[-1]]>heights[i]:
                print(ans)
                idx = st.pop()
                if st:
                    ans = max(ans,heights[idx]*(i-st[-1]-1))
                else:
                    ans = max(ans, heights[idx]*i)
            st.append(i)
        # print(st)
        while st:
            idx = st.pop()
            if st:
                ans = max(ans,heights[idx]*(n-st[-1]-1))
            else:
                ans = max(ans, heights[idx]*n)
        return ans