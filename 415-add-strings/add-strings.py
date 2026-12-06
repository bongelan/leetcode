class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        l = len(num1) - 1
        j = len(num2) - 1

        c = 0
        result = []

        while l >= 0 or j >= 0 or c:

            a = int(num1[l]) if l >= 0 else 0
            b = int(num2[j]) if j >= 0 else 0

            total = a + b + c

            digit = total % 10
            c = total // 10

            result.append(str(digit))

            l -= 1
            j -= 1

        return ''.join(result[::-1])
        