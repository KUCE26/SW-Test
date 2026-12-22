#include <iostream>
#include <queue>
#include <stack>
using namespace std;

int main() {
    int n;
    cin >> n;
    stack<int> st;
    queue<int> q;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        st.push(x);
        q.push(x);
    }
    while (!st.empty()) {
        cout << st.top() << " ";  // 마지막에 넣은 것부터
        st.pop();
    }
    cout << "\n";
    while (!q.empty()) {
        cout << q.front() << " ";  // 처음에 넣은 것부터
        q.pop();
    }
    cout << "\n";
    return 0;
}
