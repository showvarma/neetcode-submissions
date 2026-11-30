class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        l = 0
        maxl = 0
        s = set(nums)
        for n in s:
            if n - 1 not in s:
                l = 1
                while n + l in s:
                    l += 1
                maxl = max(maxl, l)
        return maxl


        