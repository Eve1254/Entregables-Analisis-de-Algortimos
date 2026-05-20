class Solution:
    def canPartition(self, nums):
        total = sum(nums)
        
        # Si la suma total es impar → imposible
        if total % 2 != 0:
            return False
        
        target = total // 2
        
        dp = [False] * (target + 1)
        dp[0] = True  # siempre se puede formar suma 0

        for num in nums:
            for i in range(target, num - 1, -1):
                dp[i] = dp[i] or dp[i - num]

        return dp[target]