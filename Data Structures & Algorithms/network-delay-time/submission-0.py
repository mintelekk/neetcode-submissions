from typing import List
import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #Build adjacency list:
        # edges[u] = [(v, travel_time), ...]
        edges = defaultdict(list)

        for u, v, time in times:
            edges[u].append((v, time))

        # (total_time, node)
        min_heap = [(0, k)]
        visited = set()
        last_time = 0

        while min_heap:
            current_time, node = heapq.heappop(min_heap)

            # This node was already processed using a shorter path
            if node in visited:
                continue

            visited.add(node)
            last_time = current_time

            # Try reaching each neighboring node
            for neighbor, travel_time in edges[node]:
                if neighbor not in visited:
                    heapq.heappush(
                        min_heap,
                        (current_time + travel_time, neighbor)
                    )

        # If not every node was reached, the signal cannot reach all nodes
        if len(visited) != n:
            return -1

        return last_time