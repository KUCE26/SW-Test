#include <iostream>
using namespace std;

int main() {
    //[main
    int n, start, k;
    cin >> n >> start >> k;                  // 자리 0 ~ n-1
    int pos = (start + k % n + n) % n;       // 음수도 안전
    cout << pos << "\n";
    //]
    return 0;
}
