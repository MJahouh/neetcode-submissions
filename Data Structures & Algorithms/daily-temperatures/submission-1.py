class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        days = [[temperatures[0], 0]] #pair, with [temp, index]
        out = [0]*len(temperatures)
        for i in range(1, len(temperatures)):
            while days and temperatures[i]>days[-1][0]:
                out[days[-1][1]]=i-days[-1][1]
                days.pop()
            days.append([temperatures[i], i])


        return out
