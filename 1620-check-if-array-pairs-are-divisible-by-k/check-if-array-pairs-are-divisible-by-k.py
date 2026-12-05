class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        dict={}
        for i in arr:
            x=i%k
            if k-x in dict and dict[k-x]>0:
                dict[k-x]-=1
            elif x in dict:
                dict[x]+=1
            else:
                dict[x]=1           
        for i in dict:
            if i!=0 and dict[i]!=0:
                return False
        return True                              
                    
       
            


              
        
        
        

        
        

        