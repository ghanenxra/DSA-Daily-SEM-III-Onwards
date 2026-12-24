class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n=len(shifts)
        suffix=[0]*n
        suffix[n-1]=shifts[n-1]

        for i in range(n-2,-1, -1):
            suffix[i]=suffix[i+1]+shifts[i]
        temp=list(s)
        for j in range(len(s)):
            temp[j]=chr((ord(s[j])-ord('a')+suffix[j])%26+ord('a'))
            # temp[j]=chr(ord(s[j])+(suffix[j]))

        return "".join(temp)