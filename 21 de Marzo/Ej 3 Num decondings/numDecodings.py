class Solution:
    def numDecodings(self, s):
        if not s or s[0] == '0':
            return 0

        n = len(s)
        dp0 = 1  # dp[i-2]
        dp1 = 1  # dp[i-1]

        for i in range(1, n):
            current = 0

            # Caso 1: un dígito válido (1–9)
            if s[i] != '0':
                current += dp1

            # Caso 2: dos dígitos válidos (10–26)
            two_digit = int(s[i-1:i+1])
            if 10 <= two_digit <= 26:
                current += dp0

            dp0 = dp1
            dp1 = current

        return dp1
