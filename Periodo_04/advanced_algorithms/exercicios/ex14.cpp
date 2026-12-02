#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;

    vector<string> tabuleiro(n);
    for (int i = 0; i < n; i++)
        cin >> tabuleiro[i];

    vector<vector<bool>> visitado(n, vector<bool>(m, false));

    int encontradas = 0, restantes = 0;

    int dl[] = {-1, 1, 0, 0};
    int dc[] = {0, 0, -1, 1};

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (tabuleiro[i][j] == '.' || visitado[i][j]) continue;

            queue<pair<int,int>> fila;
            fila.push({i, j});
            visitado[i][j] = true;

            bool toda_atingida = true;

            while (!fila.empty()) {
                auto [l, c] = fila.front();
                fila.pop();

                if (tabuleiro[l][c] != 'X')
                    toda_atingida = false;

                for (int d = 0; d < 4; d++) {
                    int nl = l + dl[d];
                    int nc = c + dc[d];

                    if (nl < 0 || nl >= n || nc < 0 || nc >= m) continue;
                    if (visitado[nl][nc] || tabuleiro[nl][nc] == '.') continue;

                    visitado[nl][nc] = true;
                    fila.push({nl, nc});
                }
            }

            if (toda_atingida)
                encontradas++;
            else
                restantes++;
        }
    }

    cout << encontradas << " " << restantes << "\n";

    return 0;
}
