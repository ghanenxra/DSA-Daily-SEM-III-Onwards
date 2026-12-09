class Solution:
    def integerBreak(self, n: int) -> int:
        if n==2 or n==3:
            return n-1
        dp=[0]*(n+1)
        dp[2]=1
        dp[3]=2

        for i in range(4, n+1):
            best=0
            for j in range(1,i):
                temp=i-j
                if dp[temp]>temp:
                    piece=dp[temp]
                else:
                    piece=temp
                product=j*piece

                if product>best:
                    best=product
            dp[i]=best

        return dp[n]