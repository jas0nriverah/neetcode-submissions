class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arrivalTime = []
        cars = sorted(zip(position,speed), reverse = True)

        
        for pos, s in cars:
            time = (target - pos) / s

            if not arrivalTime or time > arrivalTime[-1]:
                arrivalTime.append(time)
        
        return len(arrivalTime)
            