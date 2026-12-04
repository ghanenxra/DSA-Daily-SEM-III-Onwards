class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        ans=[words[0]]

        for i in words[1:]:
            if sorted(i)!=sorted(ans[-1]):
                ans.append(i)

        return ans


        
        # for i in words:
        #     k=i+1
        #     for j in set(i):
        #         if i.count(j)!=(k).count(j):
        #             pass
        #         words.pop(i)
        # return words
        
