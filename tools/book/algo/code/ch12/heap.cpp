#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int main() {
    //[decl
    priority_queue<int> big;                                // 큰 것
    priority_queue<int, vector<int>, greater<int>> small;   // 작은 것
    for (int x : {5, 2, 8, 1}) {
        big.push(x);
        small.push(x);
    }
    cout << big.top() << " " << small.top() << "\n";   // 8 1
    //]
    //[pair
    typedef pair<int, int> P;                 // (비용, 번호)
    priority_queue<P, vector<P>, greater<P>> pq;
    pq.push({7, 1});
    pq.push({3, 9});
    pq.push({3, 2});
    cout << pq.top().first << " " << pq.top().second << "\n"; // 3 2
    //]
}
