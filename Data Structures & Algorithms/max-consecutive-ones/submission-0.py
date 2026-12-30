class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
      sum_ = 0
      max_ = 0
      for i in range(len(nums)):
        sum_ = sum_+nums[i]
        
        if nums[i]!=1:
            max_ = max(max_, sum_)
            sum_ = 0
      
      return max(sum_, max_)
        
        