
"We are given a string S we have to slice it such that the characters in each slice should "
"not repeat and return total number of slices"
"Example 'cycle'->2   it can be splitted into ['cy','cle'] its length is 2 "




#My Solution

def split_min(S):
    
    ans=[]#the resultant list where I will store the final slices
    substr=""#to store each slices 
    l=len(S)
    for i in range(0,l):
        substr+=S[i]#append each characters one by one
        
        if(len(substr)!=len(set(substr))):#it means last added character was repeated so slice it from there
            
            ans.append(substr[:len(substr)-1])#append to the ans array excluding the last character
            substr=substr[-1]#the last  character which was duplicate is now made the first character of substr
            
    if(substr):
        ans.append(substr)
        
    
    return ans,len(ans)


print(split_min("cycle"))
print(split_min("world"))
print(split_min("abcbcacty"))
print(split_min("dddd"))

            




