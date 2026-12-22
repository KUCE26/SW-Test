#include <iostream>
using namespace std;

int main() {
    //[loop
    int x;
    int count = 0, sum = 0;
    while (cin >> x) {      // 읽는 데 성공한 동안만 반복
        count++;
        sum += x;
    }
    cout << count << " " << sum << "\n";
    //]
    return 0;
}
