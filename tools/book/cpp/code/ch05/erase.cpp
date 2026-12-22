#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[bad
    vector<int> v = {1, 2, 4, 5, 6};
    for (int i = 0; i < (int)v.size(); i++) {
        if (v[i] % 2 == 0) v.erase(v.begin() + i);   // i 번 칸 삭제
    }
    for (int x : v) cout << x << " ";
    cout << "\n";
    //]
    return 0;
}
