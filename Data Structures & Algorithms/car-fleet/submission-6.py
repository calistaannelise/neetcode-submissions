class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = deque()
        index_pos = []
        for i, pos in enumerate(position):
            index_pos.append((pos, i))
        index_pos.sort(reverse=True)

        for pos, i in index_pos:
            time = (target - pos) / speed[i]
            if not fleets:
                fleets.append(time)
            else:
                if time > fleets[-1]:
                    fleets.append(time)
        return len(fleets)


