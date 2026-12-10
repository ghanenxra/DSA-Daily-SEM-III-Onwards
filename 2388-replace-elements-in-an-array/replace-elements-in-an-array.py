class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        locate={}

        for i in range(len(nums)):
            locate[nums[i]]=i

        for old, new in operations:
            temp=locate.pop(old)
            nums[temp]=new
            locate[new]=temp

        return nums