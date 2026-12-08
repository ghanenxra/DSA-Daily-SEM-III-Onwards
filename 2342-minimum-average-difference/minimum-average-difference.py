class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        curr_sum = 0
        min_diff = float('inf')
        ans = 0

        for i in range(n):
            curr_sum += nums[i]
            left_avg = curr_sum // (i + 1)
            right_avg = (total - curr_sum) // (n - i - 1) if i != n - 1 else 0
            
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans