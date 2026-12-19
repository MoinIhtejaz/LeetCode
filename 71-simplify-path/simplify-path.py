import re
class Solution(object):
    def simplifyPath(self, path):
        path = re.sub(r'/+', '/', path)
        split_array = []
        split_array = path.split('/')
        stack = []
        for i in split_array :
            if i != '/' and i!='.' and i != '..' and i != "":
                stack.append(i)
            elif i == '..' and len(stack) != 0:
                stack.pop()
        #re constructing the string
        new_string = ""
        for i in stack:
            new_string = new_string + '/' + i
        if new_string == "":
            return '/'
        return new_string