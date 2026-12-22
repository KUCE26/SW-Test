#include <iostream>
#include <map>
using namespace std;

int a[100000];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> a[i];
    //[loop
    map<int, int> count;              // 구간 안의 값별 개수
    int left = 0, best = 0;
    for (int right = 0; right < n; right++) {
        count[a[right]]++;
        while (count[a[right]] > 1) { // 같은 값이 두 개
            count[a[left]]--;
            if (count[a[left]] == 0) count.erase(a[left]);
            left++;
        }
        if ((int)count.size() > best) best = count.size();
    }
    //]
    cout << best << "\n";
}
