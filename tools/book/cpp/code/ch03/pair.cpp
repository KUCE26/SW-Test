#include <iostream>
using namespace std;

int main() {
    //[find
    int n, target;
    cin >> n >> target;
    int a[100];
    for (int i = 0; i < n; i++) cin >> a[i];

    bool found = false;
    for (int i = 0; i < n && !found; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == target) {
                cout << i << " " << j << "\n";
                found = true;
                break;            // 안쪽 반복만 끝난다
            }
        }
    }
    if (!found) cout << "none" << "\n";
    //]
    return 0;
}
