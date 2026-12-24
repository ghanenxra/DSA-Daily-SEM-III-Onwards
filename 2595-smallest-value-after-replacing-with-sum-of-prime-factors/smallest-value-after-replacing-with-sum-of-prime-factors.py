class Solution:
    def smallestValue(self, n: int) -> int:
        while True:
            temp=n
            factor_sum=0
            d=2

            while d*d<=temp:
                while temp%d==0:
                    factor_sum=factor_sum+d
                    temp=temp//d
                d=d+1
        
            if temp>1:
                factor_sum+=temp
            if factor_sum==n:
                return n
            n=factor_sum