class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)<3: return max(nums)
        dp = []
        dp.append(nums[0])
        dp.append(nums[1])
        m = dp[0]
        for i in range(2,len(nums)):
            dp.append(nums[i] + m)
            m = max(dp[i-1], m)

        return max(m,dp[-1])
# return dp[-1]