#include <iostream>
#include <string>
using namespace std;

int n, target, a[15], ways;

//[solve
void solve(int i, int value, string expr) {
    if (i == n) {
        if (value == target) {
            cout << expr << "\n";
            ways++;
        }
        return;
    }
    string num = to_string(a[i]);
    solve(i + 1, value + a[i], expr + "+" + num);
    solve(i + 1, value - a[i], expr + "-" + num);
}
//]

int main() {
    cin >> n >> target;
    for (int i = 0; i < n; i++) cin >> a[i];
    solve(1, a[0], to_string(a[0]));   // 첫 수는 그대로
    cout << ways << "\n";
}
