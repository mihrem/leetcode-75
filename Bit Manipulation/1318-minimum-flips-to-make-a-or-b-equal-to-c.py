class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        count=0
        largest=max(a.bit_length(),b.bit_length(),c.bit_length())
        for i in range(largest):
            a1=a&1
            b1=b&1
            c1=c&1
            add=a1|b1
            if add^c1:
                if c1==1:
                    count+=1
                else:
                    count+=b1+a1
            a>>=1
            b>>=1
            c>>=1
        return count