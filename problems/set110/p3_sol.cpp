#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    vector<int> card(n);
    for (int i = 0; i < n; i++) cin >> card[i];
    sort(card.begin(), card.end()); // 이분 탐색 전에 정렬
    for (int i = 0; i < q; i++) {
        int x;
        cin >> x;
        int first = lower_bound(card.begin(), card.end(), x) - card.begin();
        int last = upper_bound(card.begin(), card.end(), x) - card.begin();
        int count = last - first; // x 인 카드 수
        if (count == 0) cout << "0 -1\n";
        else cout << count << " " << first + 1 << "\n";
    }
    return 0;
}
