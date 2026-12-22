#include <iostream>
#include <stack>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    //[loop
    vector<int> ans(n, -1);
    stack<int> wait;           // 아직 답이 없는 자리 번호
    for (int i = 0; i < n; i++) {
        while (!wait.empty() && a[wait.top()] < a[i]) {
            ans[wait.top()] = a[i];    // i가 첫 번째 큰 값
            wait.pop();
        }
        wait.push(i);
    }
    //]
    for (int x : ans) cout << x << " ";
    cout << "\n";
}
