class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        if len(nums)==3:
            return nums[0]*nums[1]*nums[2]
        
        nums.sort()

        return max(nums[0]*nums[1]*nums[-1], nums[-1]*nums[-2]*nums[-3])
