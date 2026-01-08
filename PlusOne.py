#https://leetcode.com/problems/plus-one/description/
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        resultadoNum= int("".join(map(str,digits)))
        resultado=list(map(int,str(resultadoNum+1)))
        return resultado