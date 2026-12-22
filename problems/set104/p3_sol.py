s = input()
st = []  # 리스트를 스택으로 사용
for c in s:
    if st and st[-1] == c:  # 같은 글자가 붙으면 둘 다 지워요
        st.pop()
    else:
        st.append(c)
if not st:
    print("EMPTY")
else:
    print("".join(st))
