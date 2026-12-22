#include <iostream>
using namespace std;

int main() {
    //[while
    int x;
    cin >> x;
    int sum = 0;
    while (x > 0) {
        sum += x % 10;     // 마지막 자리를 더한다
        x /= 10;           // 마지막 자리를 버린다
    }
    cout << sum << "\n";
    //]
    return 0;
}
