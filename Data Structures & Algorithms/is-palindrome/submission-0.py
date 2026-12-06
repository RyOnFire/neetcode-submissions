class Solution:
    def isPalindrome(self, s: str) -> bool:
        myarr = []
        for char in s:
            if char.isalnum():
                myarr.append(char.lower())
        newarr = myarr[::-1]
        if myarr == newarr:
            return True
        else:
            return False
