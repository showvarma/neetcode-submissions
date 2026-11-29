class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i, n in enumerate(nums):
            if n > 0:
                break                      # sorted: no way to reach 0 anymore
            if i > 0 and n == nums[i - 1]:
                continue                   # skip duplicate first numbers

            t = -n
            l, r = i + 1, len(nums) - 1
            while l < r:
                s = nums[l] + nums[r]
                if s == t:
                    res.append([n, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1             # skip duplicate second numbers
                elif s < t:
                    l += 1
                else:
                    r -= 1
        return res