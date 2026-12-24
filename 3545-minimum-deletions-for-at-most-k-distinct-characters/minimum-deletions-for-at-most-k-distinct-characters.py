class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count={}
        for i in range(len(s)):
            char=s[i]
            if char in count:
                count[char]+=1
            else:
                count[char]=1
        
        sorting=sorted(count.values())
        temp=len(sorting)-k

        if temp<=0:
            return 0
        
        delete=0

        for i in range(temp):
            delete+=sorting[i]
        return delete





        # temp4=list(s)
        # temp4.sort()
        # temp4=set(s)
        
        # min_len=1
        # min_list=[]
        # if len(temp4)<=k:
        #     return 0
        # for i in range(len(s)-1):
        #     if s[i]==s[i+1]:
        #         min_len+=1
        #     if s[i]!=s[i+1]:
        #         min_list.append(min_len)
        #         min_len=1
        # min_list.append(min_len)
        # # temp.sort()
        # ans=0
        # temp3=min_list
        # temp3.sort()
        # # list(temp)
        # while len(temp3)>k:
        #     temp2=temp3.pop(0)
        #     ans+=int(temp2)
        # return ans
        # # return min(min_list)
        
        # # return len(temp)-k