# 1 2 3

# 1 2 
# 1 3
# 2 3
# 123
# arr = [1 , 2 ,3 ,4]

# # brute force
# def bf(arr):
#     for i in range(0,len(arr)):
#         for j in range(i,len(arr)):
#             for k in range(i,j+1):
#                 print(arr[k], sep=' ',end=' ')
#             print("\n")


def recSubArray(nums, temp, res, idx):
    if len(nums) == idx:
        if temp:  # Avoid adding duplicate empty lists
            res.append(temp[:])
        return

    # Case 1: Exclude the current element
    recSubArray(nums, temp, res, idx + 1)

    # Case 2: Include the current element if it's the start of a new subarray
    if len(temp) == 0:
        temp.append(nums[idx])
        recSubArray(nums, temp, res, idx + 1)
        temp.pop()

    # Case 3: Include the current element if it continues the last tracked subarray
    elif temp[-1] == nums[idx - 1]:
        temp.append(nums[idx])
        recSubArray(nums, temp, res, idx + 1)
        temp.pop()

nums = [1,2,3]
temp=[]
res = []
idx=0
recSubArray(nums,temp,res,idx)

print(res)