#include <iostream>
using namespace std;

int main() {
    long long k;
    cin >> k;
    //[search
    // x 이하인 3 또는 5의 배수가 k개 이상인 첫 x
    long long low = 1, high = 3 * k, answer = high;
    while (low <= high) {
        long long x = (low + high) / 2;
        long long count = x / 3 + x / 5 - x / 15;
        if (count >= k) {
            answer = x;           // 후보. 더 작은 쪽도 본다
            high = x - 1;
        } else {
            low = x + 1;
        }
    }
    //]
    cout << answer << "\n";
}
