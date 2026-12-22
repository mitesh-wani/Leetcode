class Solution:
    def jump(self, nums: list[int]) -> int:
        left=right=count=0
        n=len(nums)
        while right<n-1:
            maxi=-1
            for i in range(left,right+1):
                maxi=max(maxi,nums[i]+i)
            left=right+1
            count+=1
            right=maxi
        return count