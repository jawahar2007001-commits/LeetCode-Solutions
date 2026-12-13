class Solution(object):
    def arrangeCoins(self, n):
        l,r=1,n
        res=0
        while l<=r:
            mid=l+(r-l)//2
            coin_needed=mid*(mid+1)//2
            if coin_needed<=n:
                res=mid
                l=mid+1
            else:
                r=mid-1
        return res
        """
        :type n: int
        :rtype: int
        """
        