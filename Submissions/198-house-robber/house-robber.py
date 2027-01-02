class Solution:
    def getmax(self,i : int,nums: list[int],dp: list[int]) -> int:
        
        if dp[i] != -1:
            return dp[i]
        else:
            if i == len(nums) -2:
                dp[i] =  max(nums[-1],nums[-2])
            elif i == len(nums)-1:
                dp[i] = nums[-1]
            else:
                dp[i] = max(nums[i] + self.getmax(i+2,nums,dp),self.getmax(i+1,nums,dp))
            return dp[i]



    def rob(self, nums: list[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums[0] , nums[1])
        else:
            i = 0
            dp = [-1] * (len(nums)+1)
            return self.getmax(i,nums,dp)
        
        