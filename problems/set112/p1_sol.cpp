#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int q;
    cin >> q;
    priority_queue<int, vector<int>, greater<int>> pq;
    for (int i = 0; i < q; i++) {
        int type;
        cin >> type;
        if (type == 1) {
            int value;
            cin >> value;
            pq.push(value);
        } else if (pq.empty()) {
            cout << -1 << "\n";
        } else {
            cout << pq.top() << "\n";
            pq.pop();
        }
    }
    return 0;
}
