#include <iostream>
using namespace std;

//[fn
int gcd(int a, int b) {
    if (b == 0) return a;          // 끝나는 조건
    return gcd(b, a % b);          // 더 작은 문제를 부른다
}

long long power(long long x, int n) {
    if (n == 0) return 1;          // x 의 0 제곱
    return x * power(x, n - 1);
}
//]

int main() {
    int a, b;
    cin >> a >> b;
    cout << gcd(a, b) << " " << power(2, 10) << "\n";
    return 0;
}
