class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        rows = len(wall)

        lengths_to_left = []
        for row in wall:
            length_to_left = 0
            for brick in row:
                length_to_left += brick
                lengths_to_left.append(length_to_left)
        
        c = Counter(lengths_to_left)
        if len(c.values()) == 1:
            return rows
        most_common_length_to_left = c.most_common(2)[1][1]
        return rows - most_common_length_to_left


                

        