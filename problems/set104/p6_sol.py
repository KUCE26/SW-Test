# C++ 처럼 0 쪽으로 버리는 나눗셈 (// 는 음수에서 더 작은 쪽으로 내려요)
def divide(a, b):
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        return -q
    return q


def main():
    n = int(input())
    tokens = input().split()
    st = []
    for i in range(n):
        t = tokens[i]
        if t == "+" or t == "-" or t == "*" or t == "/":
            if len(st) < 2:
                print("ERROR")
                return
            b = st.pop()  # 먼저 꺼낸 값이 오른쪽
            a = st.pop()
            if t == "/" and b == 0:
                print("ERROR")
                return
            if t == "+":
                st.append(a + b)
            elif t == "-":
                st.append(a - b)
            elif t == "*":
                st.append(a * b)
            else:
                st.append(divide(a, b))
        else:
            st.append(int(t))
    if len(st) != 1:
        print("ERROR")
    else:
        print(st[-1])


main()
