class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = []
        dp.append(0)
        dp.append(cost[0])
        for i in range(2,len(cost)+1):
            dp.append(min(dp[i-1]+cost[i-1], dp[i-2]+cost[i-2]))
        result0 = dp[-1]

        dp[0]=cost[1]+cost[0]+1
        dp[1]=0
        for i in range(2,len(cost)+1):
            dp[i]=(min(dp[i-1]+cost[i-1], dp[i-2]+cost[i-2]))
        return min(dp[-1],result0)