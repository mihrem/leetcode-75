class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        stack=[]
        n=len(temperatures)
        output=[0]*n
        for i in range(0,n):
            while stack and temperatures[i]>temperatures[stack[-1]]:
                previous=stack.pop()
                output[previous]=i-previous 
            stack.append(i) 
        return output

    