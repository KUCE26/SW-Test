#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[keep
    vector<int> v = {1, 2, 4, 5, 6};
    vector<int> odd;                 // 남길 것만 새로 담는다
    for (int x : v) {
        if (x % 2 != 0) odd.push_back(x);
    }
    v = odd;                         // 통째로 바꾼다
    for (int x : v) cout << x << " ";
    cout << "\n";
    //]
    return 0;
}
