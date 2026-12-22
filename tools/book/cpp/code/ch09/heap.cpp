#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int main() {
//[max
    priority_queue<int> big;                 // 큰 것 먼저
    for (int x : {5, 1, 8, 3}) big.push(x);
    cout << big.top() << "\n";               // 8
    big.pop();
    big.push(6);
    cout << big.top() << "\n";               // 6
//]
//[min
    priority_queue<int, vector<int>, greater<int>> small;
    for (int x : {5, 1, 8, 3}) small.push(x);
    while (!small.empty()) {
        cout << small.top() << " ";          // 1 3 5 8
        small.pop();
    }
    cout << "\n";
//]
//[pair
    using P = pair<int, int>;                // (시간, 번호)
    priority_queue<P, vector<P>, greater<P>> pq;
    pq.push({7, 1});
    pq.push({3, 2});
    pq.push({3, 0});
    auto [t, id] = pq.top();                 // 시간, 번호가 작은 것
    cout << t << " " << id << "\n";          // 3 0
//]
    return 0;
}
