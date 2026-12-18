def subsets(nums,temp,res,idx):
    # print("i am called", nums,temp,res,idx)
    if len(nums)==idx:
        res.append(temp[:])
        return

    temp.append(nums[idx])
    subsets(nums,temp,res,idx+1)
    temp.pop()

    next_idx = idx +1
    while ( next_idx<len(nums) and nums[idx]==nums[next_idx]): next_idx += 1
    subsets(nums,temp,res,next_idx)

nums = [1,2,3,3,2,3,3,3]
temp=[]
res = []
idx=0
nums.sort()
subsets(nums,temp,res,idx)

print(res)
