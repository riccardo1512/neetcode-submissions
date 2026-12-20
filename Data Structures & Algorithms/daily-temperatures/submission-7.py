class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        stack = [] # (temperature, index)

        for j in range(len(temperatures)):
            while stack and temperatures[j] > stack[-1][0]:
                temperature, index = stack.pop()
                res[index] = j - index

            stack.append((temperatures[j], j))
        return res
        