import re
class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """ 
        path = re.sub(r"/+", "/", path)
        #removed the extra slashes
        stack = []
        stack = path.split('/')
        new_stack = []
        for i in stack:
            if (i != "" and i!= ".." and i!='.'):
                new_stack.append(i)
            elif i == ".." and len(new_stack) != 0:
                new_stack.pop()
        new_string = ""
        for i in new_stack :
            new_string = new_string + '/' + i
        if len(new_stack) ==0:
            #empty 
            return "/"

        return new_string