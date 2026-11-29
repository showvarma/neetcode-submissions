class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)

        h = []

        for num in c.keys():
            heapq.heappush(h, (c[num], num))
            if len(h) > k:
                heapq.heappop(h)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(h)[1])
        return res