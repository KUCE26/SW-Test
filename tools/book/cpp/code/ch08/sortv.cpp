#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>
using namespace std;

void print(const vector<int>& v) {
    for (int x : v) cout << x << " ";
    cout << "\n";
}

int main() {
//[vec
    vector<int> v = {5, 2, 8, 2, 9};
    sort(v.begin(), v.end());                  // 작은 것부터
    print(v);                                  // 2 2 5 8 9
    sort(v.begin(), v.end(), greater<int>());  // 큰 것부터
    print(v);                                  // 9 8 5 2 2
//]
//[part
    int a[5] = {5, 2, 8, 2, 9};
    sort(a + 1, a + 4);          // 1번부터 3번까지만
    for (int x : a) cout << x << " ";  // 5 2 2 8 9
    cout << "\n";
//]
    return 0;
}
