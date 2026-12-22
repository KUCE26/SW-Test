#include <iostream>
using namespace std;

int main() {
//[ops
    int a = 12, b = 10;            // 1100, 1010
    cout << (a & b) << "\n";       // 8  : 1000
    cout << (a | b) << "\n";       // 14 : 1110
    cout << (a ^ b) << "\n";       // 6  : 0110
    cout << (~a) << "\n";          // -13
    cout << (a << 1) << " " << (a >> 2) << "\n";  // 24 3
//]
//[flag
    int mask = 0;
    mask |= 1 << 2;                // 2번 켜기
    mask |= 1 << 5;                // 5번 켜기
    cout << mask << "\n";          // 36
    if (mask & (1 << 5)) cout << "on\n";
    mask &= ~(1 << 2);             // 2번 끄기
    mask ^= 1 << 0;                // 0번 뒤집기
    cout << mask << "\n";          // 33
    long long big = 1LL << 40;     // 31칸 이상은 1LL
    cout << big << "\n";           // 1099511627776
//]
    return 0;
}
