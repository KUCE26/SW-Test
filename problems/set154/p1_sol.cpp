#include <iostream>
using namespace std;

int smaller(int a, int b) {
    if (a < b) return a;     // 작은 쪽을 돌려줌
    return b;
}

int main() {
    int a, b, c;
    cin >> a >> b >> c;
    int low = smaller(smaller(a, b), c);
    cout << low << "\n";
    cout << low * 2 << "\n";
    return 0;
}
