class Solution:
    def secondHighest(self, s: str) -> int:
        mylist = {'0':0,'1':0,'2':0,'3':0,'4':0,'5':0,'6':0,'7':0,'8':0,'9':0}
        for i in s:
            if i in mylist.keys():
                mylist[i] += 1
        
        mylist = [int(key) for key,value in mylist.items() if value != 0]
        mylist = mylist[::-1]

        if len(mylist) <= 1:
            return -1
        else:
            return mylist[1]
        
        