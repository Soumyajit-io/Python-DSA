
# Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.






class Solution(object):
    def minSubArrayLen(self, target, nums):
        i = j = 0
        n = len(nums)

        curr_sum = 0
        minlen = float('inf')

        while j < n:
            curr_sum += nums[j]

            while curr_sum >= target:
                leng = j - i + 1
                minlen = min(minlen, leng)

                curr_sum -= nums[i]
                i += 1

            j += 1

        return 0 if minlen == float('inf') else minlen