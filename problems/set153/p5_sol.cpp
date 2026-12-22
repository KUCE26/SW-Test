#include <iostream>
using namespace std;

int main() {
    int n, s;
    cin >> n >> s;
    int a[100];
    for (int i = 0; i < n; i++) cin >> a[i];

    bool found = false;
    for (int i = 0; i < n && !found; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == s) {
                cout << i + 1 << " " << j + 1 << "\n";  // 1번부터
                found = true;
                break;
            }
        }
    }
    if (!found) cout << "NONE" << "\n";
    return 0;
}
