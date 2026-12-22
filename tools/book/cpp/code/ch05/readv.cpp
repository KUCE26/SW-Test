#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[main
    int n;
    cin >> n;
    vector<int> a(n);                 // 크기를 알고 만든다
    for (int& x : a) cin >> x;        // 참조로 읽는다

    for (int i = n - 1; i >= 0; i--) cout << a[i] << " ";
    cout << "\n";
    //]
    return 0;
}
