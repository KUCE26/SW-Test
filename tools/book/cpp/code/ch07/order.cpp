#include <algorithm>
#include <iostream>
#include <tuple>
#include <utility>
using namespace std;

int main() {
//[main
    pair<int, int> a = {3, 9}, b = {4, 1}, c = {3, 2};
    cout << (a < b) << "\n";   // 1 : first 3 < 4
    cout << (c < a) << "\n";   // 1 : first 같고 2 < 9
    pair<int, int> m = max(a, max(b, c));
    cout << m.first << " " << m.second << "\n";  // 4 1

    tuple<int, int, int> x = {1, 5, 0}, y = {1, 4, 9};
    cout << (y < x) << "\n";   // 1 : 둘째에서 4 < 5
//]
    return 0;
}
