#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int total = 0, wrong = 0;
    for (int i = 0; i < n; i++) {
        char order;
        cin >> order;
        switch (order) {
            case 't': total += 3; break;
            case 'c': total += 5; break;
            case 's': total += 1; break;
            default: wrong++; break;   // 그 밖의 글자
        }
    }
    cout << total << "\n" << wrong << "\n";
    return 0;
}
