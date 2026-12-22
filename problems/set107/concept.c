#include <stdbool.h>

int n;
int path[20];
bool used[20];

void solve(int depth) {
    // 가지치기: 가망이 없으면 여기서 return
    if (depth == n) {
        // 하나 완성: 세거나, 최솟값을 고치거나, 출력
        return;
    }
    for (int i = 0; i < n; i++) {
        if (used[i]) continue;   // 쓸 수 없는 선택은 건너뜀
        used[i] = true;          // 고르고
        path[depth] = i;
        solve(depth + 1);        // 들어가고
        used[i] = false;         // 되돌리기
    }
}
