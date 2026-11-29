class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = {}
        f = [[] for i in range(len(nums) + 1)]

        for i, n in enumerate(nums):
            c[n] = 1 + c.get(n, 0)
        
        for n, c in c.items():
            f[c].append(n)
        
        res = []
        for i in range(len(f) - 1, 0, -1):
            for num in f[i]:
                res.append(num)
                if len(res) == k:
                    return res

        