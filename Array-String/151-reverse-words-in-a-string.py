class Solution:
    def reverseWords(self, s: str) -> str:
        result=s.split()
        reversed=""
        for a in result[::-1]:
            reversed+=a
            reversed+=" "

        return reversed.strip()