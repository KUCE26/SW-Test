#include <iostream>
using namespace std;

int main() {
    int n, s;
    int a[100];
    cin >> n >> s;
    for (int i = 0; i < n; i++) cin >> a[i];
    int count = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == s) count++;  // 쌍 하나당 한 번
        }
    }
    cout << count << "\n";
    return 0;
}
