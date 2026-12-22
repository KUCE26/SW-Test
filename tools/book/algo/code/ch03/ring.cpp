#include <iostream>
using namespace std;

int main() {
    //[ring
    int n, q;
    cin >> n >> q;                   // 자리 0 … n-1
    int pos = 0;
    while (q--) {
        long long k;                 // 음수면 반대 방향
        cin >> k;
        pos = (pos + k % n + n) % n; // 항상 0 … n-1
        cout << pos << " ";
    }
    cout << "\n";
    //]
}
