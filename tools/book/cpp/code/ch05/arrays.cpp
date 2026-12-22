#include <iostream>
using namespace std;

int main() {
    //[init
    int a[5] = {3, 1};          // 나머지는 0
    int b[5] = {};              // 모두 0
    int g[2][3] = {{1, 2, 3}, {4, 5, 6}};

    for (int x : a) cout << x << " ";
    cout << "| " << b[4] << " | " << g[1][2] << "\n";
    //]
    return 0;
}
