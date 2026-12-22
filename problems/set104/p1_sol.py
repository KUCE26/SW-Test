n = int(input())
st = []
for box in input().split():
    st.append(int(box))
while st:
    x = st.pop()
    print(x, end=" ")
print()
