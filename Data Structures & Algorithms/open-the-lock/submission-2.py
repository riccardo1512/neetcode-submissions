class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        res = 0
        node = "0000"
        visited = set(deadends)
        if node in visited or target in visited:
            return -1

        begin = {node}
        end = {target}
        visited.add(node)

        queue = deque([node])
        while begin and end:
            if len(begin) > len(end):
                begin, end = end, begin

            res += 1
            
            tmp = set()
            for node in begin:
                
                for i in range(4):
                    for j in [-1, 1]:
                        digit = str((int(node[i]) + j) % 10)
                        num = node[:i] + digit + node[i+1:]
                        
                        if num in end:
                            return res

                        if num not in visited:
                            tmp.add(num)
                            visited.add(num)
            begin = tmp
            

        return -1