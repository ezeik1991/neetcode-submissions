class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:
            return False
        brackets_dict = {
            "{": "}",
            "(": ")",
            "[": "]"
        }
        closed = list()
        s = list(s)
        while s:
            el = s.pop(0)
            if el in brackets_dict:
                closed.append(brackets_dict[el])
            else:
                if not closed: return False
                cl_el = closed.pop()
                if cl_el != el:
                    return False
        return True if not s and not closed else False

        