# Given a weighted undirected graph and a source vertex src. We need to find the shortest path distances from the source vertex to all other vertices in the graph.
# Note: The given graph does not contain any negative edge.
import heapq
#  Example Input: src = 0, adj[][] = [[[1, 4], [2, 8]], [[0, 4], [4, 6], [2,3]], [[0, 8], [3, 2], [1,3]], [[2, 2], [4, 10]], [[1, 6], [3, 10]]]

import math
def dijkstra(src, adj):

    dist = [math.inf] * len(adj)
    dist[0] = 0

    pq = []
    heapq.heappush(pq, (0, src))

    while pq:
        d, u = heapq.heappop(pq)
        if  d > dist[u]:
            continue
        else:
            for v, w in adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))

    return dist

src = 0
adj = [[[1, 4], [2, 8]], [[0, 4], [4, 6], [2,3]], [[0, 8], [3, 2], [1,3]], [[2, 2], [4, 10]], [[1, 6], [3, 10]]]
print(dijkstra(src, adj))









