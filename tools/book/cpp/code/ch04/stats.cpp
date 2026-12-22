#include <iostream>
using namespace std;

//[fn
void stats(const int a[], int n, int& lo, int& hi) {
    lo = a[0];
    hi = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] < lo) lo = a[i];
        if (a[i] > hi) hi = a[i];
    }
}
//]

int main() {
    //[call
    int n;
    cin >> n;
    int a[100];
    for (int i = 0; i < n; i++) cin >> a[i];
    int lo, hi;
    stats(a, n, lo, hi);          // 결과 두 개를 받아 온다
    cout << lo << " " << hi << "\n";
    //]
    return 0;
}
