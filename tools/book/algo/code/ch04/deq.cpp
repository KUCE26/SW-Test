#include <deque>
#include <iostream>
using namespace std;

int main() {
    //[use
    deque<int> d;
    d.push_back(2);                // 2
    d.push_back(7);                // 2 7
    d.push_front(4);               // 4 2 7
    cout << d.front() << " " << d.back() << "\n";   // 4 7
    d.pop_back();                  // 4 2
    d.push_front(d.back());        // 2 4 2
    d.pop_back();                  // 2 4  (오른쪽으로 한 칸 돌림)
    for (int x : d) cout << x << " ";
    cout << "\n";
    //]
}
