class Brackets(object):
    def isValid(s: str) -> bool:
        stack = []
        mapping = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in mapping:  # if it's a closing bracket
                print('char',char)
                # Pop from stack if not empty, otherwise use a dummy value
                top_element = stack.pop() if stack else '#'
                print(mapping[char])
                print(top_element)
                if mapping[char] != top_element:
                    return False
            else:
                # It's an opening bracket, push onto stack
                stack.append(char)
                print('1: stack :' ,stack)

        # If stack is empty, all brackets matched
        return not stack

    print(isValid("()[]"))