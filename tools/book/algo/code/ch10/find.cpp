#include <iostream>
using namespace std;

int a[100000];

int main() {
    int n, x;
    cin >> n >> x;
    for (int i = 0; i < n; i++) cin >> a[i];   // 작은 것부터
    //[loop
    int low = 0, high = n - 1, found = -1;
    while (low <= high) {               // 후보가 남아 있는 동안
        int mid = (low + high) / 2;
        if (a[mid] == x) {
            found = mid;
            break;
        }
        if (a[mid] < x) low = mid + 1;  // 왼쪽 절반을 버린다
        else high = mid - 1;            // 오른쪽 절반을 버린다
    }
    //]
    cout << found << "\n";
}
