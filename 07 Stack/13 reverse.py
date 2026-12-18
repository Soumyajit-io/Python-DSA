class Solution:
    def pushhh(self,st,v):
        if len(st)==0:
            st.append(v)
            return
        x=st.pop()
        self.pushhh(st,v)
        st.append(x)
    def reverseStack(self, st):
        if len(st)==0:
            return 
        x =st.pop()
        self.reverseStack(st)
        self.pushhh(st,x)
        