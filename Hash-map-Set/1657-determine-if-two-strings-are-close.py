class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        count1={}
        count2={}
        if len(word1)!=len(word2):
            return False
        if set(word1)!=set(word2):
            return False
        for char in word1:
            if char in count1:
                count1[char]+=1
            else:
                count1[char]=1
        for char in word2:
          if char in count2:
            count2[char]+=1
          else:
            count2[char]=1
        return sorted(count1.values())==sorted(count2.values())