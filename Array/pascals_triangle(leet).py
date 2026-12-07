'''118. Pascal's Triangle
You are given an integer numRows.
Return the first numRows of Pascal's triangle.
In Pascal's triangle, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1.


Example 1:

Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

Example 2:

Input: numRows = 1
Output: [[1]]

Constraints:
1 <= numRows <= 30'''
class Solution:
    def generate(self, num: int) -> list[list[int]]:
        pt=[[1],[1,1]]
        if num==1:
            return [pt[0]]
        elif num==2:
            return pt
        else:
            for j in range(num-2):
                b=[]
                for i in range(len(pt[len(pt)-1])-1):
                    b.append(pt[len(pt)-1][i]+pt[len(pt)-1][i+1])
                b.append(1)
                f=b[::-1]
                f.append(1)
                pt.append(f[::-1])
            return pt
