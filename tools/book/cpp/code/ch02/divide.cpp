#include <iostream>
using namespace std;

int main() {
    //[div
    int a, b;
    cin >> a >> b;
    cout << a / b << " " << a % b << "\n";          // 몫, 나머지
    cout << -a / b << " " << -a % b << "\n";        // 음수일 때
    cout << (double)a / b << "\n";                  // 먼저 바꾸고
    cout << static_cast<double>(a) / b << "\n";     // 같은 뜻
    cout << (double)(a / b) << "\n";                // 이미 늦었다
    cout << (a + b - 1) / b << "\n";                // 올림 나눗셈
    //]
    return 0;
}
