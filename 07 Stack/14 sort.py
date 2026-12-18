class Solution:
    def sortedway(self,st,x):
        if len(st)==0 or st[-1]<x:
            st.append(x)
            return
        else:
            e = st.pop()
            self.sortedway(st,x)
            st.append(e)
    def sortStack(self, st):
        # code here 
        if len(st)==0:
            return
        x = st.pop()
        self.sortStack(st)
        self.sortedway(st,x)