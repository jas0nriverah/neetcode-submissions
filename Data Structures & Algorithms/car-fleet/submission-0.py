from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        fleet_distance = 0
        fleet_speed = 1

        for pos, velocity in sorted(zip(position, speed), reverse=True):
            distance = target - pos
            # A strictly longer arrival time starts a new fleet.
            if fleets == 0 or distance * fleet_speed > fleet_distance * velocity:
                fleets += 1
                fleet_distance = distance
                fleet_speed = velocity

        return fleets