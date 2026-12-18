class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dic={}
        for i in arr:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1
        l=[]
        for i in dic:
            l.append(dic[i])
        
        if len(l)==len(set(l)):
            return True
        else:
            return False
        