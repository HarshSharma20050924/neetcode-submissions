class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!=len(t):
            return False

        arr = [0]*255

        for char in range(len(s)):
            arr[ord(s[char])]+=1
            arr[ord(t[char])]-=1 
        for  i in arr:
            if i!=0:
                return False
        return True                  

        
        