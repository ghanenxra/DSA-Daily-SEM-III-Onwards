class Solution:
    def secondHighest(self, s: str) -> int:
        temp=[0, 1, 2, 3, 4,5 ,6 ,7, 8, 9]
        curr=[]
        for ch in s:
            if ch.isdigit():
                num=int(ch)
                curr.append(num)

        if len(curr)<2 or len(set(curr))<2:
            return -1

        sortt=sorted(set(curr))
        return sortt[-2]
#

        # storage=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        # temp=[]
        # for ch in s:
        #     if ch.isdigit():
        #         temp.append(ch)
        

