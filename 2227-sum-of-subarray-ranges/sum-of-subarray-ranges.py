class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        temp=0
        # mon_stack=[]

        for i in range(n):
            curr_min=curr_max=nums[i]
            for j in range(i,n):
                curr_min=min(curr_min, nums[j])
                curr_max=max(curr_max, nums[j])
                temp+=curr_max-curr_min
                # temp+=(max(nums[i:j+1])-min(nums[i:j+1]))

        return temp
