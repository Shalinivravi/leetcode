
        
class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:

        fact = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]

        temp = n
        total = 0

        while temp > 0:
            digit = temp % 10
            total = total + fact[digit]
            temp = temp // 10

        return sorted(str(total)) == sorted(str(n))
