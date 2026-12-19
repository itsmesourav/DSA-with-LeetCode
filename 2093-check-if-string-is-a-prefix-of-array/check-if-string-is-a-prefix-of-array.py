class Solution(object):
    def isPrefixString(self, s, words):
        result = ""

        for word in words:
            result += word

            if result == s:
                return True
            
            if len(result) >= len(s):
                return False
        
        return False