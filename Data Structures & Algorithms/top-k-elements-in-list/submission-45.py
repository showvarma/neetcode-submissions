#Bucket Sort
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        res = []
        f = [[] for i in range(len(nums) + 1)]

        for x, c in c.items():
            f[c].append(x)

        for i in range(len(f) - 1, 0, -1):
            for x in f[i]:
                res.append(x)
                if len(res) == k:
                    return res