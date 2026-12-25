class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        h = []
        for x, c in c.items():
            heapq.heappush(h, (c, x))
            if len(h) > k:
                heapq.heappop(h)
        return [x for c, x in h]
        