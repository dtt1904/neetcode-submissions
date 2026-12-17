class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)<3: return max(nums)
        dp = []
        dp.append(nums[0])
        dp.append(nums[1])
        m = dp[0]
        #run from 0
        for i in range(2,len(nums)-1):
            dp.append(nums[i] + m)
            m = max(dp[i-1], m)
        resultf0 = max(m,dp[-1])
        
        #run from 1
        dp = []
        dp.append(nums[0])
        dp.append(nums[1])
        dp.append(nums[2])
        m = dp[1]
        for i in range(3,len(nums)):
            dp.append(nums[i] + m)
            m = max(dp[i-1], m)
        
        resultf1 = max(dp[-1], m)
        return max(resultf0, resultf1)
# return dp[-1]