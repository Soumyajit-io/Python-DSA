from collections import deque 
class Solution(object):
    def countStudents(self, stu, sand):
        """
        :type students: List[int]
        :type sandwiches: List[int]
        :rtype: int
        """
        d= deque()
        ns= len(stu)
        for i in range(ns):
            d.append(stu[i])
        count=0
        k= 0
        while(len(d) and count<len(d)):
            ele= d.popleft()
            if ele == sand[k]:
                k+=1
                count=0
            else:
                count+=1
                d.append(ele)
        return len(d)