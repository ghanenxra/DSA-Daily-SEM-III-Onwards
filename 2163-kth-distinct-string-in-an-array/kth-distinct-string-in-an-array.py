class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hist={}
        for ch in arr:
            if ch in hist:
                hist[ch]+=1
            else:
                hist[ch]=1
        temp=0
        for l,r in hist.items():
            if r==1:
                temp+=1
                if temp==k:
                    return l        
        return ""
                