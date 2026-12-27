class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = 0
        stack = []
        for op in operations:
            if op == "+":
                score = stack[-1] + stack[-2]
            elif op == "D":
                score = stack[-1] * 2 
            elif op == "C": 
                total -= stack.pop()
                continue
            else: 
                score = int(op)
            stack.append(score)
            total += score
        return total