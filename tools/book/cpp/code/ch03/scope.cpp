#include <iostream>
using namespace std;

int main() {
    //[scope
    int x = 1;
    for (int i = 0; i < 2; i++) {
        int x = 100;          // 안쪽의 다른 x
        x += i;
        cout << x << " ";
    }
    cout << x << "\n";        // 바깥 x 는 그대로
    //]
    return 0;
}
