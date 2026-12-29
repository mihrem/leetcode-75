from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radiant_senator=deque()
        dire_senator=deque()
        length=len(senate)
        for i in range(length):
            if senate[i]=="R":
                radiant_senator.append(i)
            else:
                dire_senator.append(i)
        while radiant_senator and dire_senator:
            r_voting=radiant_senator.popleft()
            d_voting=dire_senator.popleft()
            if r_voting<d_voting:
                radiant_senator.append(r_voting+length)
            else:
                dire_senator.append(d_voting+length)
        if radiant_senator:
            return "Radiant"
        else:
            return "Dire"