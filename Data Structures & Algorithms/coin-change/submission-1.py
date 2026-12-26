class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        dp = [10001] * (amount + 1)
        for coin in coins:
            if coin <= amount:
                dp[coin] = 1
                dp[0] = 0
        for i in range(1,amount+1):
            for j in coins:
                if j < i:
                    dp[i] = min(dp[i],1+dp[i-j])
        if dp[amount] > 10000:
            return -1
        return dp[amount]