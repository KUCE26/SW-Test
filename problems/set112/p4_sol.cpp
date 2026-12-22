#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    priority_queue<long long, vector<long long>, greater<long long>> pots;
    for (int i = 0; i < n; i++) {
        long long size;
        cin >> size;
        pots.push(size);
    }
    long long total = 0;
    while (pots.size() > 1) {
        long long first = pots.top(); // 가장 작은 둘
        pots.pop();
        long long second = pots.top();
        pots.pop();
        total += first + second;
        pots.push(first + second); // 섞은 것도 다시 후보
    }
    cout << total << "\n";
    return 0;
}
