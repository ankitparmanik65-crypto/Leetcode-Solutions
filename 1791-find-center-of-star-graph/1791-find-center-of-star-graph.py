class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # Unpack the two nodes of the first edge
        u, v = edges[0]

        # The center node must appear in every edge, including the second one
        return u if u in edges[1] else v