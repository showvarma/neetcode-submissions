class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c= Counter(nums)
        res = []
        l = []

        for x, c in c.items():
            res.append((c, x))
        res.sort()

        for i in range(len(nums)):
            l.append(res.pop()[-1])
            if len(l) == k:
                return l


        