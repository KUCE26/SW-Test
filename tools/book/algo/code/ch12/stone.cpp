#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n;
    cin >> n;
    //[loop
    priority_queue<int> pq;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        pq.push(x);
    }
    while (pq.size() > 1) {
        int a = pq.top(); pq.pop();   // 가장 무거운 돌
        int b = pq.top(); pq.pop();   // 그다음 돌
        if (a > b) pq.push(a - b);    // 남은 조각을 다시 넣는다
    }
    cout << (pq.empty() ? 0 : pq.top()) << "\n";
    //]
}
