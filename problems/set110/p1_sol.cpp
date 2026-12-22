#include <iostream>
using namespace std;

int main() {
    int n, x;
    int a[1000];
    cin >> n >> x;
    for (int i = 0; i < n; i++) cin >> a[i];
    int low = 0, high = n - 1;
    int position = -1, count = 0;
    while (low <= high) {
        int mid = (low + high) / 2;
        count++;
        if (a[mid] == x) {
            position = mid + 1;
            break;
        }
        if (a[mid] < x) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    cout << position << " " << count << "\n";
    return 0;
}
