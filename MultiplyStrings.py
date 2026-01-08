#https://leetcode.com/problems/multiply-strings/
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        multiplo1=int(num1)
        multiplo2=int(num2)
        resultado=multiplo1*multiplo2
        return str(resultado)
        