#include <iostream>
using namespace std;

//[def
struct Time {
    int m, s;                      // 분, 초

    int total() const {            // 멤버 함수
        return m * 60 + s;
    }
    bool operator<(const Time& o) const {
        if (m != o.m) return m < o.m;  // 분이 먼저
        return s < o.s;                // 같으면 초
    }
};
//]

int main() {
//[use
    Time a = {2, 5}, b = {1, 50};
    cout << a.total() << "\n";      // 125
    cout << b.total() << "\n";      // 110
    if (b < a) cout << "b first\n";  // b first
    Time best = a;
    if (b < best) best = b;
    cout << best.m << ":" << best.s << "\n";  // 1:50
//]
    return 0;
}
