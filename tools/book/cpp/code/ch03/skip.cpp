#include <iostream>
using namespace std;

int main() {
    //[loop
    int x, sum = 0;
    while (cin >> x) {
        if (x < 0) continue;    // 이번 것만 건너뛴다
        if (x == 0) break;      // 반복문을 끝낸다
        sum += x;
    }
    cout << sum << "\n";
    //]
    return 0;
}
