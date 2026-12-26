class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        for i in bulbs:
            if i in count:
                count[i]+=1
            if i not in count:
                count[i]=1
        temp=[]
        for k,v in count.items():
            if v%2!=0 or v==1:
                temp.append(k)
            
        return sorted(temp)
            
