class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels=['a','e','i','o','u']
        word=s[:k]
        num_vowel=0
    
        for letter in word:
            if letter  in vowels:
                num_vowel+=1
        maximum=num_vowel
        for i in range(k,len(s)):
            if s[i-k] in vowels:
                num_vowel-=1
            if s[i] in vowels:
                num_vowel+=1 

           
            maximum=max(num_vowel,maximum)
            
        return maximum