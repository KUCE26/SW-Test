#include <iostream>
using namespace std;

int main() {
    //[scan
    int n;
    cin >> n;
    int a[100];
    for (int i = 0; i < n; i++) cin >> a[i];

    int i = 0;
    while (i < n && a[i] > 0) {   // 번호 검사가 먼저
        i++;
    }
    cout << i << "\n";            // 앞에서부터 이어진 양수의 수
    //]
    return 0;
}
