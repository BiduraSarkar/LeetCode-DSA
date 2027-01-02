class Solution:
    def fib(self, n: int) -> int:

        if n == 0:
            return 0 
        elif n <= 2:
            return 1
        
        mylist = [0] * (n+1)
        mylist[0] = 0
        mylist[1] = 1

        for i in range(2,n+1):
            mylist[i] = mylist[i-1]+mylist[i-2]
        
        return mylist[n]

        