import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {n1:[] for n1 in range(n)}
        for s, d, p in flights:
            adj[s].append((p, d))
        minH = []
        # (cost, current_node, stops)
        heapq.heappush(minH, (0, src, 0))
        # Track minimum stops to reach each node
        min_stops = [float('inf')] * n
            
        while minH:
            cost1, current, stops = heapq.heappop(minH)
            if current == dst:
                return cost1
            if stops > k or stops >= min_stops[current]:
                continue
            min_stops[current] = stops
            for cost2, curr2 in adj[current]:
                heapq.heappush(minH, (cost1 + cost2, curr2, stops + 1))
        return -1