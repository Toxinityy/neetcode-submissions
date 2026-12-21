class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_num = 0
        temp = 1
        for i in sorted(nums_set, reverse=True):
            if (i - 1) in nums_set:
                temp += 1
            else:
                max_num = max(max_num, temp)
                temp = 1

        return max_num