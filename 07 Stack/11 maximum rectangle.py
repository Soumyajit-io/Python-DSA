class Solution(object):
    
    def maximalRectangle(self, matrix):
        """
        :type matrix: List[List[str]]
        :rtype: int
        """
        area = 0
        temp = [0]*len(matrix[0])
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == "1":
                    temp[j] += 1
                else:
                    temp[j] = 0
            area = max(area,self.largestRectangleArea(temp))
        return area