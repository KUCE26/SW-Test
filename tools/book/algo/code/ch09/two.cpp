#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    int n, a, b;
    int cut = 0, paint = 0;
    cin >> n;
    //[time
    for (int i = 0; i < n; i++) {
        cin >> a >> b;                    // 주어진 순서대로
        cut += a;                         // 재단이 끝나는 시각
        paint = max(paint, cut) + b;      // 둘 다 준비돼야 칠한다
    }
    //]
    cout << paint << "\n";
}
