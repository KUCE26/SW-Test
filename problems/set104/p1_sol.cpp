#include <iostream>
#include <stack>
using namespace std;

int main() {
    int n;
    cin >> n;
    stack<int> st;
    for (int i = 0; i < n; i++) {
        int card;
        cin >> card;
        st.push(card);
    }
    while (!st.empty()) {
        int x = st.top(); st.pop();
        cout << x << " ";
    }
    cout << "\n";
    return 0;
}
