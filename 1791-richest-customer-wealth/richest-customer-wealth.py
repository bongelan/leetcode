class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        mx=0
        for i in range(len(accounts)):
            total=0
            for j in range(len(accounts[i])):
                total+=accounts[i][j]
                mx=max(total , mx)

        return mx
        