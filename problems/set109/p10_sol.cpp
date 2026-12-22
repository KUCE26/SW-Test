#include <algorithm>
#include <iostream>
using namespace std;

struct Hat {
    int a, b, q;
};

Hat hat[1005];

bool cmp(const Hat &x, const Hat &y) {
    if (x.q != y.q) return x.q > y.q;  // 여왕의 주문 먼저
    int gx = (x.a < x.b) ? 0 : 1;      // 0: 재단이 짧은 모둠 (앞)
    int gy = (y.a < y.b) ? 0 : 1;
    if (gx != gy) return gx < gy;
    if (gx == 0) return x.a < y.a;     // 앞 모둠은 재단이 짧은 순
    return x.b > y.b;                  // 뒤 모둠은 칠이 긴 순
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> hat[i].a >> hat[i].b >> hat[i].q;
    sort(hat, hat + n, cmp);
    int cut = 0;    // 재단이 끝난 시각
    int paint = 0;  // 칠이 끝난 시각
    for (int i = 0; i < n; i++) {
        cut += hat[i].a;
        paint = max(paint, cut) + hat[i].b;
    }
    cout << paint << "\n";
    return 0;
}
