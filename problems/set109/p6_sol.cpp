#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

string num[105];

// a를 b보다 앞에 둘 때가 더 크면 true
bool cmp(const string &a, const string &b) {
    return a + b > b + a;
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> num[i];
    sort(num, num + n, cmp);
    if (num[0] == "0") {  // 맨 앞이 0이면 전부 0
        cout << 0 << "\n";
        return 0;
    }
    for (int i = 0; i < n; i++) cout << num[i];
    cout << "\n";
    return 0;
}
