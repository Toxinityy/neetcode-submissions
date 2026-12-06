class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = []
        
        i = 0
        while i < len(nums):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(prefix[-1] * nums[i-1])
            i += 1
        
        i = len(nums)-1
        while i >= 0:
            if i == len(nums)-1:
                suffix.append(1)
            else:
                suffix.append(suffix[-1] * nums[i+1])
            i -= 1
        suffix.reverse()
        
        i = 0
        while i < len(nums):
            prefix[i] = prefix[i] * suffix[i]
            i += 1
        return prefix