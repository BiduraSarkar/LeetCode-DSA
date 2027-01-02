class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        elif n == 2:
            return 2
        
        mylist = [0] * (n+1)
        mylist[0] = 0
        mylist[1] = 1
        mylist[2] = 2
        for i in range(3,n+1):
            mylist[i] = mylist[i-1] + mylist[i-2]
        return mylist[n]
        