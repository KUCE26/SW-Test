#include <iostream>
using namespace std;

//[proto
bool isEven(int x);             // 선언: 이런 함수가 있다

int main() {
    int x;
    cin >> x;
    cout << (isEven(x) ? "even" : "odd") << "\n";
    return 0;
}

bool isEven(int x) {            // 정의: 실제 내용
    return x % 2 == 0;
}
//]
