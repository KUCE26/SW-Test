#include <iostream>
#include <string>
using namespace std;

//[fn
int total(int n, int depth) {      // 1부터 n까지의 합
    string pad(depth * 2, ' ');    // 깊을수록 들여 쓴다
    cout << pad << "in " << n << "\n";
    int result = 0;                // 멈추는 조건: n == 0
    if (n > 0) result = n + total(n - 1, depth + 1);
    cout << pad << "out " << n << " = " << result << "\n";
    return result;
}
//]

int main() {
    int n;
    cin >> n;
    total(n, 0);
}
