s = input()
st = []
ok = True
for c in s:
    if c == "(" or c == "[" or c == "{":
        st.append(c)
    else:
        if not st:
            ok = False
            break
        t = st.pop()
        if (c == ")" and t != "(") or (c == "]" and t != "[") or (c == "}" and t != "{"):
            ok = False
            break
if st:
    ok = False
print("YES" if ok else "NO")
