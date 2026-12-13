class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        x=0
        y=0
        n=len(s)

        for ch in t:
            if ch==s[x]:
                x+=1
                if x==n:
                    return True
                if y<x:
                    y=x
                    continue
            
            elif x==y:
                y+=1
                if y==n:
                    return True
                continue
            
            if ch==s[y]:
                y+=1
                if y==n:
                    return True
            
        return False