class Solution:
    def countHomogenous(self, s: str) -> int:
        temp=0
        MOD=10**9 + 7 
        total_chars=0

        for i in range(len(s)):
            if s[i]==s[i-1]:
                temp+=1
            else:
                temp=1
            total_chars=(total_chars+temp)%MOD
        return total_chars