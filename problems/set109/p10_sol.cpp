#include <algorithm>
#include <iostream>
using namespace std;

struct Part {
    int a, b, q;
};

Part part[1005];

bool cmp(const Part &x, const Part &y) {
    if (x.q != y.q) return x.q > y.q;  // 긴급 부품 먼저
    int gx = (x.a < x.b) ? 0 : 1;      // 0: 절삭이 짧은 모둠 (앞)
    int gy = (y.a < y.b) ? 0 : 1;
    if (gx != gy) return gx < gy;
    if (gx == 0) return x.a < y.a;     // 앞 모둠은 절삭이 짧은 순
    return x.b > y.b;                  // 뒤 모둠은 도장이 긴 순
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> part[i].a >> part[i].b >> part[i].q;
    sort(part, part + n, cmp);
    int cut = 0;    // 절삭이 끝난 시각
    int paint = 0;  // 도장이 끝난 시각
    for (int i = 0; i < n; i++) {
        cut += part[i].a;
        paint = max(paint, cut) + part[i].b;
    }
    cout << paint << "\n";
    return 0;
}
