num = []
op = []


def level(c):
    if c == "*" or c == "/":
        return 2
    if c == "+" or c == "-":
        return 1
    return 0  # 여는 괄호


def calc():  # 맨 위 기호 하나 계산
    c = op.pop()
    b = num.pop()
    a = num.pop()
    if c == "/" and b == 0:
        return False
    if c == "+":
        num.append(a + b)
    elif c == "-":
        num.append(a - b)
    elif c == "*":
        num.append(a * b)
    else:
        # C++ 처럼 0 쪽으로 버리는 나눗셈 (// 는 음수에서 더 작은 쪽으로 내려요)
        q = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            q = -q
        num.append(q)
    return True


def solve(s):
    i = 0
    while i < len(s):
        c = s[i]
        if "0" <= c <= "9":
            x = 0
            while i < len(s) and "0" <= s[i] <= "9":
                x = x * 10 + int(s[i])
                i += 1
            i -= 1
            num.append(x)
        elif c == "(" or c == "[" or c == "{":
            op.append(c)
        elif c == ")" or c == "]" or c == "}":
            while op and level(op[-1]) > 0:
                if not calc():
                    return False
            opening = "("
            if c == "]":
                opening = "["
            if c == "}":
                opening = "{"
            if not op or op[-1] != opening:
                return False
            op.pop()
        else:
            while op and level(op[-1]) >= level(c):  # 같은 순위는 왼쪽부터
                if not calc():
                    return False
            op.append(c)
        i += 1
    while op:
        if level(op[-1]) == 0:  # 닫히지 않은 괄호
            return False
        if not calc():
            return False
    return True


s = input()
if solve(s):
    print(num[-1])
else:
    print("ERROR")
