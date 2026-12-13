class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x=len(word1)
        y=len(word2)
        new_word=""
        if x==y:
            for i in range(x):
                new_word+=word1[i]
                new_word+=word2[i]
            return new_word
        elif x < y:
            for i in range(x):
                new_word+=word1[i]
                new_word+=word2[i]
            for j in range(x,y):
                new_word+=word2[j]   
            return new_word
        else:
            for i in range(y):
                new_word += word1[i]
                new_word += word2[i]
            for j in range(y, x):
                new_word += word1[j]
            return new_word

