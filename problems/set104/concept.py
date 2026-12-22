from collections import deque

st = []
st.append(1)        # 위에 쌓기
if st:
    top = st[-1]    # 맨 위 보기
    st.pop()        # 맨 위 버리기

q = deque()
q.append(1)         # 뒤에 줄 서기
while q:
    front = q[0]    # 맨 앞 보기
    q.popleft()     # 맨 앞 내보내기
