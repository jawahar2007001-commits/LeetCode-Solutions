class Solution(object):
    def addDigits(self, num):
        while num>=10:
            sums=0
            while num>0:
                a=num%10
                sums+=a
                num//=10
            num=sums
        return num
           
            
        
        """
        :type num: int
        :rtype: int
        """
        