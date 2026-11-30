class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        c = Counter(nums)
        l = []
        for x in c:
            res.append((c[x], x))
        res.sort()

        while k > 0:
            l.append(res.pop()[-1])
            k -= 1
        return l

        