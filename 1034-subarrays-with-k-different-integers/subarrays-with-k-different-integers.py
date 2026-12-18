class Solution:
    def countAt(self,nums,k):
        n=len(nums)
        m={}
        j,res=0,0
        for i in range(n):
            m[nums[i]]=m.get(nums[i],0)+1 
            while len(m)>k:
                m[nums[j]]-=1
                if m[nums[j]]==0:
                    m.pop(nums[j]) 
                j+=1 
            res+=(i-j+1)
        return res
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        return self.countAt(nums,k) - self.countAt(nums,k-1)