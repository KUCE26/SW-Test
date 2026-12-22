#include <iostream>
using namespace std;

int main() {
    int money;
    int coin[5] = {500, 100, 50, 10, 1};
    int count = 0;
    cin >> money;
    for (int i = 0; i < 5; i++) {
        count += money / coin[i];
        money %= coin[i];
    }
    cout << count << "\n";
    return 0;
}
