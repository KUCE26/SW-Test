#include <iostream>
using namespace std;

//[fn
bool isPrime(int x) {
    if (x < 2) return false;
    for (int d = 2; d * d <= x; d++) {
        if (x % d == 0) return false;   // 반복 중에도 바로 끝
    }
    return true;
}
//]

//[main
int main() {
    int n;
    cin >> n;
    int found = 0;
    for (int x = 2; found < n; x++) {
        if (isPrime(x)) {
            cout << x << " ";
            found++;
        }
    }
    cout << "\n";
    return 0;
}
//]
