#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;

    cout << (a & b) << "\n";   // 둘 다 1인 자리
    cout << (a | b) << "\n";   // 하나라도 1인 자리
    cout << (a ^ b) << "\n";   // 서로 다른 자리
    cout << (a << 2) << "\n";  // 4배
    cout << (a >> 1) << "\n";  // 2로 나눈 몫
    return 0;
}
