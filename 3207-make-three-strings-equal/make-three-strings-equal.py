class Solution:
    def findMinimumOperations(self, s1: str, s2: str, s3: str) -> int:
        if s1[0]!=s2[0] or s2[0]!=s3[0] or s1[0]!=s3[0]:
            return -1
        
        a=len(s1)
        b=len(s2)
        c=len(s3)

        least=min(a,b,c)
        temp=0
        for i in range(least):
            if s1[i]==s2[i]==s3[i]:
                temp+=1
            else:
                break

        return (a-temp)+(b-temp)+(c-temp)

