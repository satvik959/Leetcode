class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        if c<0:
            return False
        a = 0
        b = isqrt(c)
        while a<=b:
            total = a**2+b**2
            if total == c:
                return True
            elif total<c:
                a+=1
            else:
                b-=1
        return False
            

        
        