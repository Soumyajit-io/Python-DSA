def subsets(nums,temp,res,idx):
    print("i am called", nums,temp,res,idx)
    if len(nums)==idx:
        res.append(temp[:])
        return

    subsets(nums,temp,res,idx+1)
    temp.append(nums[idx])
    subsets(nums,temp,res,idx+1)
    temp.pop()

nums = [1,2,3]
temp=[]
res = []
idx=0
subsets(nums,temp,res,idx)

print(res)