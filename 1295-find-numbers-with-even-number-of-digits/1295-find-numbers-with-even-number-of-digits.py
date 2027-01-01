class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        digitCount = 0
        for i in nums:
            n = i
            num = 0
            while n!=0:
                r = n%10
                print("r",r)
                n = n//10 
                print("n", n)
                count += 1
                num = num*10 
                num = num+r 
                print(i, ":" , count)
            print(i, ":" , count)
            if count%2==0:
                print(i, ":", digitCount)
                digitCount += 1
                print(i, ":", digitCount)
            count = 0
        return digitCount
