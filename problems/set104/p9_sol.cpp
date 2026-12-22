#include <iostream>
#include <deque>
#include <vector>
using namespace std;

int main() {
    int n, d;
    cin >> n >> d;
    vector<int> h(n);
    for (int i = 0; i < n; i++) cin >> h[i];
    deque<int> mx, mn;  // 번호 저장: 맨 앞이 구간의 최댓값 / 최솟값
    int left = 0, best = 0, start = 0;
    for (int r = 0; r < n; r++) {
        if (h[r] == 0) {  // 측정 실패 지점 다음부터 새로 시작
            mx.clear();
            mn.clear();
            left = r + 1;
            continue;
        }
        while (!mx.empty() && h[mx.back()] <= h[r]) mx.pop_back();
        while (!mn.empty() && h[mn.back()] >= h[r]) mn.pop_back();
        mx.push_back(r);
        mn.push_back(r);
        while (h[mx.front()] - h[mn.front()] > d) {
            left++;
            if (mx.front() < left) mx.pop_front();
            if (mn.front() < left) mn.pop_front();
        }
        if (r - left + 1 > best) {  // 더 길 때만 바꾸면 앞의 것이 남아요
            best = r - left + 1;
            start = left + 1;
        }
    }
    cout << best << " " << start << "\n";
    return 0;
}
