from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.points_count = defaultdict(int)
        self.points = []

    def add(self, point: List[int]) -> None:
        if (point[0], point[1]) in self.points_count:
            self.points_count[(point[0], point[1])]= self.points_count[(point[0], point[1])]+1
        else:
            self.points_count[(point[0], point[1])] = 1
        self.points.append((point[0], point[1]))

    def count(self, point: List[int]) -> int:

        ans = 0
        for qx, qy in self.points:
            if abs(qx-point[0])== abs(qy-point[1]) and not qx== point[0] and not qy == point[1]:
                if self.points_count[(qx, point[1])] and self.points_count[(point[0], qy)]:
                #Check corners
                    ans += self.points_count[(qx, point[1])] * self.points_count[(point[0], qy)]
        return ans