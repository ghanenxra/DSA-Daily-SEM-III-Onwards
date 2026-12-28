class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        temp=[0]*(n+1)
        on_range=[]
        for i in range(n):
            if lights[i]>0:
                left=max(0,i-lights[i])
                right=min(n-1,i+lights[i])
                temp[left]+=1
                temp[right+1]-=1

        curr=0
        new=0
        dark=-1

        for i in range(n):
            curr+=temp[i]

            if curr==0 and i>dark:
                new+=1
                dark=i+2
        return new


