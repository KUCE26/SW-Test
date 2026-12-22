#include <iostream>
using namespace std;

int main() {
    //[mul
    int a, b;
    cin >> a >> b;
    int cut = 1LL * a * b;        // int 칸에 담으면 잘린다
    long long ok = 1LL * a * b;   // long long 으로 곱하고 담는다
    cout << cut << "\n";
    cout << ok << "\n";
    //]
    return 0;
}
