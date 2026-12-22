#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    //[main
    auto twice = [](int x) { return x * 2; };   // 이름 붙인 람다
    cout << twice(21) << "\n";

    int a[5] = {4, 1, 5, 2, 3};
    sort(a, a + 5, [](int x, int y) {           // 8장에서 자세히
        return x > y;                           // 큰 것이 앞
    });
    for (int x : a) cout << x << " ";
    cout << "\n";
    //]
    return 0;
}
