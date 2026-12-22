#include <deque>
#include <iostream>
using namespace std;

int main() {
    int len, t;
    cin >> len >> t;
    //[trail
    deque<int> tail;                 // 앞이 가장 최근
    for (int s = 0; s < t; s++) {
        int x;
        cin >> x;                    // 새로 밟은 칸 번호
        tail.push_front(x);          // 앞에 넣고
        if ((int)tail.size() > len)
            tail.pop_back();         // 뒤에서 뺀다
        for (int v : tail) cout << v << " ";
        cout << "\n";
    }
    //]
}
