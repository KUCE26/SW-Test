#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> box;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (x % 2 == 0) box.push_back(x);   // 짝수만 담기
    }

    int size = box.size();
    cout << size << "\n";
    if (size == 0) cout << "EMPTY";
    for (int i = size - 1; i >= 0; i--) cout << box[i] << " ";
    cout << "\n";
    return 0;
}
