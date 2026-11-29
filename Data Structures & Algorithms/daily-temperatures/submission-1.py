class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        res = [0] * n
        for index in range(n - 1, -1 , -1):
            curr = temperatures[index]
            while stack and temperatures[stack[-1]] <= curr:
                stack.pop()
            if stack:
                res[index] = stack[-1] - index
            stack.append(index)
        return res
            


            
        