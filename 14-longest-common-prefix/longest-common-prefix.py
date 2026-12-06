class Solution(object):
    def longestCommonPrefix(self, strs):

        """
        the what : need to check for all the letters matching 

        no? -> there is no common prefixes
        yes? -> have the function go through each letter in the string to compare the longest array of matching letters

        """

        """
        :type strs: List[str]
        :rtype: str
        """

        if not strs: 
            return ""
        prefix = strs[0]
        for string in strs [1:]:
            while string.find(prefix) !=0:
                prefix = prefix [:-1]
                if not prefix:
                    return""
        return prefix