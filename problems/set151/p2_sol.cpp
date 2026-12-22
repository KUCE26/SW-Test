#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    double a, b, c;
    cin >> a >> b >> c;

    double sum = a + b + c;
    cout << fixed << setprecision(2);   // 소수 둘째 자리
    cout << "sum " << sum << "\n";
    cout << "avg " << sum / 3 << "\n";
    return 0;
}
