#include <iostream>
using namespace std;

struct Record {
    int m, s;
    bool operator<(const Record& o) const {
        return m < o.m || (m == o.m && s < o.s);  // 분 먼저, 그다음 초
    }
};

int main() {
    Record a, b;
    cin >> a.m >> a.s >> b.m >> b.s;
    if (b < a) cout << 2 << "\n";
    else if (a < b) cout << 1 << "\n";
    else cout << 0 << "\n";
    return 0;
}
