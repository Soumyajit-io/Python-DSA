def pushhh(st,v):
    if len(st)==0:
        st.append(v)
        return
    x=st.pop()
    pushhh(st,v)
    st.append(x)
l = [10,20,30,40,50]
i = 0
ele = 99
print(l)
pushhh(l,ele)
print(l)
