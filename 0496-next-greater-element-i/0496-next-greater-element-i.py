class Solution:
    def nextGreaterElement(self, num1: list[int], num2: list[int]) -> list[int]:
        
        ans = []
        for i in range(len(num1)):
            for j in range(len(num2)):
                if num1[i] == num2[j]:
                    curr = -1
                    for k in range(j+1,len(num2)):
                        
                        if num2[k] >num2[j]:
                            curr = num2[k]
                            break
                    ans.append(curr)
                    
                        
                
        return ans