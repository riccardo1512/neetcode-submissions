class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        res = 0
        node = "0000"
        visited = set(deadends)
        if node in visited or target in visited:
            return -1

        queue = deque([node])
        visited.add(node)
        while queue:

            for _ in range(len(queue)):
                node = queue.popleft()

                if node == target:
                    return res
                
                for i in range(4):
                    digit = str((int(node[i]) + 1) % 10)
                    num = node[:i] + digit + node[i+1:]
                    if num not in visited:
                        queue.append(num)
                        visited.add(num)

                    digit = str((int(node[i]) - 1) % 10)
                    num = node[:i] + digit + node[i+1:]
                    if num not in visited:
                        queue.append(num)
                        visited.add(num)

            res += 1

        return -1