
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> adj;
vector<int> disc, low;
vector<bool> in_stack;
vector<int> st;

int timer, groups;

void tarjan(int start) {
    vector<int> pos(n, 0);
    vector<int> call = {start};

    while (!call.empty()) {
        int u = call.back();

        if (pos[u] == 0) {
            disc[u] = low[u] = timer++;
            st.push_back(u);
            in_stack[u] = true;
        }

        if (pos[u] < adj[u].size()) {
            int v = adj[u][pos[u]++];

            if (disc[v] == -1) {
                call.push_back(v);
            }
            else if (in_stack[v]) {
                low[u] = min(low[u], disc[v]);
            }
        }
        else {
            call.pop_back();

            if (!call.empty()) {
                int parent = call.back();
                low[parent] = min(low[parent], low[u]);
            }

            if (low[u] == disc[u]) {
                groups++;

                int v;
                do {
                    v = st.back();
                    st.pop_back();
                    in_stack[v] = false;
                } while (v != u);
            }
        }
    }
}

int main() {
    int p, t;

    while (cin >> p >> t) {
        if (p == 0 && t == 0) break;

        n = p;

        unordered_map<string, int> id;
        id.reserve(p * 2);

        for (int i = 0; i < p; i++) {
            string first, last;
            cin >> first >> last;

            id[first + " " + last] = i;
        }

        adj.assign(p, {});

        for (int i = 0; i < t; i++) {
            string first1, last1, first2, last2;
            cin >> first1 >> last1 >> first2 >> last2;

            int u = id[first1 + " " + last1];
            int v = id[first2 + " " + last2];

            adj[u].push_back(v);
        }

        disc.assign(p, -1);
        low.assign(p, -1);
        in_stack.assign(p, false);
        st.clear();

        timer = 0;
        groups = 0;

        for (int i = 0; i < p; i++) {
            if (disc[i] == -1)
                tarjan(i);
        }

        cout << groups << '\n';
    }

    return 0;
}
