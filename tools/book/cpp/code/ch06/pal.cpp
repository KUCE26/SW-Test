#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int main() {
//[main
    string s;
    cin >> s;
    string r = s;
    reverse(r.begin(), r.end());
    if (s == r) {
        cout << "YES\n";
    } else {
        cout << "NO " << r << "\n";
    }
//]
    return 0;
}
