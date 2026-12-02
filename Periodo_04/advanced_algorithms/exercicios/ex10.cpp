
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;

    while (cin >> n) {
        vector<string> names(n);
        unordered_map<string, int> id;

        for (int i = 0; i < n; i++) {
            cin >> names[i];
            id[names[i]] = i;
        }

        int m;
        cin >> m;

        vector<vector<int>> adj(n);
        vector<int> in_degree(n, 0);

        for (int i = 0; i < m; i++) {
            string a, b;
            cin >> a >> b;

            int u = id[a];
            int v = id[b];

            adj[u].push_back(v);
            in_degree[v]++;
        }

        priority_queue<string, vector<string>, greater<string>> available;

        for (int i = 0; i < n; i++) {
            if (in_degree[i] == 0)
                available.push(names[i]);
        }

        vector<string> order;

        while (!available.empty()) {
            string current = available.top();
            available.pop();

            order.push_back(current);

            int u = id[current];

            for (int v : adj[u]) {
                in_degree[v]--;

                if (in_degree[v] == 0)
                    available.push(names[v]);
            }
        }

        for (int i = 0; i < order.size(); i++) {
            if (i > 0) cout << " ";
            cout << order[i];
        }

        cout << ".\n";
    }

    return 0;
}
