class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        x = len(str1)
        y = len(str2)

        while y != 0:
            x, y = y, x % y

        gcd = x
        candidate = str1[0:gcd]
        new_word1 = candidate * (len(str1) // gcd)
        new_word2 = candidate * (len(str2) // gcd)

        if new_word1 == str1 and new_word2 == str2:
            return candidate
        else:
            return ''