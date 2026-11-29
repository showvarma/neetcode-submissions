class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        l = 0
        maxl = 0
        for x in num_set:
            if x - 1 not in num_set:
                l = 1
                while x + l in num_set:
                    l += 1
                maxl = max(maxl, l)
        return maxl

        