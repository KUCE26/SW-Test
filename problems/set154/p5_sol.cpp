#include <iostream>
using namespace std;

int gcd(int a, int b) {
    if (b == 0) return a;        // 끝나는 조건
    return gcd(b, a % b);
}

int main() {
    int n;
    cin >> n;
    int a[50];
    int g = 0;                   // gcd(0, x) 는 x
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        g = gcd(g, a[i]);        // 하나씩 이어서
    }
    cout << g << "\n";
    for (int i = 0; i < n; i++) cout << a[i] / g << " ";
    cout << "\n";
    return 0;
}
