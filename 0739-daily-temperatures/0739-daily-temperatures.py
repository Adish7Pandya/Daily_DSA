class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = {}
        stack = []
        count = 0 
        for i,temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]]<temp:
                idx = stack.pop()
                ans[idx]=i-idx
                
                
            stack.append(i)
            

        return [ans.get(i,0) for i in range(len(temperatures))]