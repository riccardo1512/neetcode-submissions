class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        matched = set()

        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue

            for i in range(len(target)):
                if t[i] == target[i]:
                    matched.add(i)
        
        return len(matched) == len(target)
        