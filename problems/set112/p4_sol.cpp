#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    priority_queue<long long, vector<long long>, greater<long long>> blocks;
    for (int i = 0; i < n; i++) {
        long long size;
        cin >> size;
        blocks.push(size);
    }
    long long total = 0;
    while (blocks.size() > 1) {
        long long first = blocks.top(); // 가장 작은 둘
        blocks.pop();
        long long second = blocks.top();
        blocks.pop();
        total += first + second;
        blocks.push(first + second); // 합친 블록도 다시 후보
    }
    cout << total << "\n";
    return 0;
}
