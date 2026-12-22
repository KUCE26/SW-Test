#include <iostream>
using namespace std;

int L[101], R[101];              // 왼쪽 자식, 오른쪽 자식(0: 없음)

//[post
void post(int v) {
    if (v == 0) return;          // 빈 자리
    post(L[v]);
    post(R[v]);
    cout << v << " ";            // 두 자식 뒤에 자기: 후위
}
//]

int main() {
    int n;
    cin >> n;
    for (int v = 1; v <= n; v++) cin >> L[v] >> R[v];
    post(1);
    cout << "\n";
}
