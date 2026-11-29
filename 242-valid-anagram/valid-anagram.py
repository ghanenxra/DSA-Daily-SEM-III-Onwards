class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        for i in set(s):
            if s.count(i)!= t.count(i):
                return False
        return True


        # count=[0]*26

        # for i,j in zip(s,t):
        #     count[ord(i)-ord('a')]+=1
        #     count[ord(j)-ord('a')]-=1

        # return all(c==0 for c in count)



        # # temp1=1
        # temp2=1
        # for i in s:
        #     temp1+=ord(i)
        # for j in t:
        #     temp2+=ord(j)
        # if temp1==temp2:
        #     return True
        # return False