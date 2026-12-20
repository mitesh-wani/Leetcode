class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        ans=0
        n=len(s)
        
        # for i in range(n):
        #     freq=[0,0,0]
              
        #     for j in range(i,n):
        #         freq[ord(s[j])-ord('a')]=1
        #         if sum(freq)==3:
        #             ans+=(n-j)
        #             break

        # return ans
        freq=[0,0,0] 
        distinct=j=0
        for i in range(n):
            idx=ord(s[i])-ord('a')
            if freq[idx]==0:
                distinct+=1
            freq[idx]+=1
            
            while distinct==3:
                ans+=(n-i)
                lidx=ord(s[j])-ord('a')
                freq[lidx]-=1
                if freq[lidx]==0:
                    distinct-=1
                j+=1
        return ans
        