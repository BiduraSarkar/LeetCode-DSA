class Solution:
    def tribonacci(self, n: int) -> int:

        if n == 0:
            return 0 
        elif n <= 2:
            return 1
        
        mylist = [0] * (n+1)
        mylist[0] = 0
        mylist[1] = 1
        mylist[2] = 1

        for i in range(3,n+1):
            mylist[i] = mylist[i-1]+mylist[i-2] + mylist[i-3]
        
        return mylist[n]

        