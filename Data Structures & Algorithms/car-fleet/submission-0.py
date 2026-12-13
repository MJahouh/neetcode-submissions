class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed))
        position, speed = map(list, zip(*cars))
        # we can calculate the time for each to know if they will get stuck
        time=[]
        out = 1
        for i in range(len(speed)):
            time.append((target - position[i])/speed[i])
        t=len(time)-1
        fleet_time = time.pop()

        while time:
            while time and time[-1] <= fleet_time:
                time.pop()

            if time:
                fleet_time = time.pop()
                out += 1
        return out


