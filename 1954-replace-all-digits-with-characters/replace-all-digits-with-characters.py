class Solution:
    def replaceDigits(self, s: str) -> str:
        temp=list(s)

        for i in range(len(s)):
            if i%2!=0:
                temp[i]=chr(ord(s[i-1])+int(s[i]))
            elif i%2==0:
                temp[i]=s[i]
        return "".join(temp)













        # temp=list(s)
        # for i in range(len(s)-1):
        #     if i%2==0:
        #         temp[i]=chr(ord(s[i-1])+ord(s[i]))
        #         s="".join(temp)
        #     if i%2!=0:
        #         temp[i]=chr(ord(s[i]))
        # return s