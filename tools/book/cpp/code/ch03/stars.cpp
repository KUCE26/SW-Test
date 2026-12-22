#include <iostream>
using namespace std;

int main() {
    //[main
    int n;
    cin >> n;
    for (int r = 1; r <= n; r++) {
        for (int c = 0; c < n - r; c++) cout << ".";
        for (int c = 0; c < r; c++) cout << "#";
        cout << "\n";                 // 한 행이 끝날 때
    }
    //]
    return 0;
}
