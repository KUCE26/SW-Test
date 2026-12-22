#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, d;
    cin >> n >> d;
    vector<int> h(n);
    for (int i = 0; i < n; i++) cin >> h[i];
    //[pair
    int cnt = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {   // 항상 i < j
            int gap = h[i] - h[j];
            if (gap < 0) gap = -gap;        // 차이의 크기
            if (gap <= d) cnt++;
        }
    cout << cnt << "\n";
    //]
}
