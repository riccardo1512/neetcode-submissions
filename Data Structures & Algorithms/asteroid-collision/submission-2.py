class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            if not stack:
                stack.append(a)
                continue
            
            while stack and stack[-1] > 0 and a < 0 and stack[-1] < -a:
                stack.pop()
            
            if stack and stack[-1] > 0 and a < 0 and stack[-1] == -a:
                stack.pop()
                continue

            if stack and stack[-1] > 0 and a < 0:
                continue

            stack.append(a)

        return stack