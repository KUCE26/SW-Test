#include <stdio.h>

int after[1001][1001];  // after[a] 에 a 뒤에 오는 모듈을 입력 순서대로 담아요
int afterCount[1001];
int indegree[1001];     // 아직 빌드하지 않은 선행 모듈의 수
int ready[1001];        // 대기 줄: head 에서 꺼내고 tail 에 넣어요
int order[1001];

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        after[a][afterCount[a]++] = b;
        indegree[b]++;
    }
    int head = 0, tail = 0;
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) ready[tail++] = i;
    }
    int count = 0;  // order 에 담은 모듈의 수
    while (head < tail) {
        int now = ready[head++];
        order[count++] = now;
        for (int i = 0; i < afterCount[now]; i++) {
            int next = after[now][i];
            // ① 여기에 한 줄: next 의 남은 선행 모듈 수를 하나 줄이세요
            if (indegree[next] == 0) ready[tail++] = next;
        }
    }
    if (count < n) {
        printf("-1\n");
    } else {
        for (int i = 0; i < n; i++) printf("%d ", order[i]);
        printf("\n");
    }
    return 0;
}
