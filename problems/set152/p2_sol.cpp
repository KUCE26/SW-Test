#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;

    long long mul = 1LL * a * b;      // 곱하기 전에 넓히기
    double avg = (double)(a + b) / 2; // 나누기 전에 바꾸기
    cout << mul << "\n";
    cout << fixed << setprecision(1) << avg << "\n";
    return 0;
}
