#include <deque>
#include <iostream>
#include <queue>
#include <stack>
using namespace std;

int main() {
//[stack
    stack<int> st;
    st.push(1); st.push(2); st.push(3);
    while (!st.empty()) {          // 비어 있지 않은 동안
        cout << st.top() << " ";   // 맨 위를 보고
        st.pop();                  // 버린다
    }
    cout << "\n";                  // 3 2 1
//]
//[queue
    queue<int> q;
    q.push(1); q.push(2); q.push(3);
    cout << q.front() << " " << q.back() << "\n";  // 1 3
    while (!q.empty()) {
        cout << q.front() << " ";
        q.pop();
    }
    cout << "\n";                  // 1 2 3
//]
//[deque
    deque<int> d = {2, 3};
    d.push_front(1);               // 앞에 넣기
    d.push_back(4);                // 뒤에 넣기
    d.pop_front();                 // 앞에서 빼기
    for (int x : d) cout << x << " ";  // 2 3 4
    cout << d[1] << "\n";          // 번호로 읽기: 3
//]
    return 0;
}
