class Solution:
    def nextGreaterElement(self, num1: list[int], num2: list[int]) -> list[int]:
        
        se = {}
        stack = []

        for i in num2:
            while stack and stack[-1]<i:
                se[stack.pop()]=i
            stack.append(i)
        return [se.get(x,-1) for x in num1]