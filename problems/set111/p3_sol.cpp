#include <iostream>
using namespace std;

int leftChild[101];
int rightChild[101];

void preorder(int node) {
    if (node == 0) return;
    cout << node << " "; // 자신 먼저
    preorder(leftChild[node]);
    preorder(rightChild[node]);
}

void inorder(int node) {
    if (node == 0) return;
    inorder(leftChild[node]);
    cout << node << " ";
    inorder(rightChild[node]);
}

void postorder(int node) {
    if (node == 0) return;
    postorder(leftChild[node]);
    postorder(rightChild[node]);
    cout << node << " "; // 자신은 마지막
}

int main() {
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> leftChild[i] >> rightChild[i];
    preorder(1);
    cout << "\n";
    inorder(1);
    cout << "\n";
    postorder(1);
    cout << "\n";
    return 0;
}
