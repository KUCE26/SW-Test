#include <climits>
#include <iostream>
using namespace std;

int main() {
    //[size
    cout << sizeof(char) << " " << sizeof(bool) << " ";
    cout << sizeof(int) << " " << sizeof(long long) << " ";
    cout << sizeof(double) << "\n";          // 바이트 수
    cout << INT_MIN << " " << INT_MAX << "\n";
    cout << LLONG_MAX << "\n";
    bool ok = 3 < 5;
    cout << ok << "\n";                      // 참은 1, 거짓은 0
    //]
    return 0;
}
