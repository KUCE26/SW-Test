#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int main() {
//[main
    string s = "cab";
    sort(s.begin(), s.end());          // 가장 앞선 순서에서 출발
    do {
        cout << s << " ";
    } while (next_permutation(s.begin(), s.end()));
    cout << "\n";   // abc acb bac bca cab cba
//]
    return 0;
}
