#include <stdio.h>

long long ready[100001];  // ready: 가장 이른 시작 시각
long long length[100001];
// 관계 목록: first[a] 부터 nextRule 을 따라가요 (0 이면 끝)
int first[100001];
int nextRule[100001];
int to[100001];
long long waitTime[100001];
int indegree[100001];
int q[100001];  // 대기 줄: head 에서 꺼내고 tail 에 넣어요

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 1; i <= n; i++) scanf("%lld %lld", &ready[i], &length[i]);
    for (int i = 1; i <= m; i++) {
        int a, b;
        long long delay;
        scanf("%d %d %lld", &a, &b, &delay);
        to[i] = b;
        waitTime[i] = delay;
        nextRule[i] = first[a];
        first[a] = i;
        indegree[b]++;
    }
    int head = 0, tail = 0;
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) q[tail++] = i;
    }
    int done = 0, last = 0;
    long long latest = 0;
    while (head < tail) {
        int now = q[head++];
        done++;
        long long finish = ready[now] + length[now];
        if (finish > latest || (finish == latest && now < last)) {
            latest = finish;
            last = now;
        }
        for (int i = first[now]; i != 0; i = nextRule[i]) {
            int next = to[i];
            long long start = finish + waitTime[i];
            if (start > ready[next]) ready[next] = start; // 가장 늦는 조건
            indegree[next]--;
            if (indegree[next] == 0) q[tail++] = next;
        }
    }
    if (done < n) printf("-1\n");
    else printf("%lld %d\n", latest, last);
    return 0;
}
