class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = [] # append (t, i) from temperatures
        res = [0]*n

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                temp, ind = stack.pop()
                res[ind] = i - ind
            stack.append((t,i))
        return res


        