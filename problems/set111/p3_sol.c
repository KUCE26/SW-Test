#include <stdio.h>

int leftChild[101];
int rightChild[101];

void preorder(int node) {
    if (node == 0) return;
    printf("%d ", node); // 자신 먼저
    preorder(leftChild[node]);
    preorder(rightChild[node]);
}

void inorder(int node) {
    if (node == 0) return;
    inorder(leftChild[node]);
    printf("%d ", node);
    inorder(rightChild[node]);
}

void postorder(int node) {
    if (node == 0) return;
    postorder(leftChild[node]);
    postorder(rightChild[node]);
    printf("%d ", node); // 자신은 마지막
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) scanf("%d %d", &leftChild[i], &rightChild[i]);
    preorder(1);
    printf("\n");
    inorder(1);
    printf("\n");
    postorder(1);
    printf("\n");
    return 0;
}
