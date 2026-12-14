class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels= ['a', 'e', 'i', 'o','u']
        count=0
        str=''
        vowels_s=[]
        for i in s:
            if i.lower() in vowels:
                vowels_s.append(i)
        for a in s:
            if a.lower() not in vowels:
                str+=a
            else:
                str+=vowels_s[-1-count]
                count+=1
        return str
            
        