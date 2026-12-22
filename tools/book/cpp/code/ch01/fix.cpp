#include <cstdio>
#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    double x;
    cin >> x;
    //[fix
    cout << x << "\n";                  // 기본 모양
    cout << fixed << setprecision(2);   // 이때부터 소수 둘째 자리
    cout << x << "\n";
    cout << x * 100 << "\n";            // 설정이 계속 남는다
    cout << 7 << "\n";                  // 정수는 그대로
    //]
    //[printf
    printf("%.2f\n", x);                // C 방식도 쓸 수 있다
    //]
    return 0;
}
