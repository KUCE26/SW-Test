#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[cmp
    vector<int> v = {4, 5, 6};
    int n = v.size();                    // int 에 담아 쓴다
    for (int i = 0; i < n; i++) cout << v[i] << " ";
    cout << "\n";

    vector<int> e;
    cout << e.size() - 1 << "\n";        // 부호 없는 0 - 1
    cout << (int)e.size() - 1 << "\n";   // 바꾸고 뺀다
    //]
    return 0;
}
