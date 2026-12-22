#include <iostream>
using namespace std;

int main() {
    long long money;                 // 21억을 넘을 수 있어요
    cin >> money;

    long long a = money / 500;
    money %= 500;                    // 남은 돈
    long long b = money / 100;
    money %= 100;
    long long c = money / 50;
    money %= 50;
    long long d = money / 10;

    cout << a << " " << b << " " << c << " " << d << "\n";
    cout << a + b + c + d << "\n";
    return 0;
}
