
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ull = unsigned long long;

ull mulmod(ull a, ull b, ull mod) {
    return (__uint128_t)a * b % mod;
}

ull powmod(ull a, ull exp, ull mod) {
    ull result = 1;
    a %= mod;

    while (exp) {
        if (exp & 1) result = mulmod(result, a, mod);
        a = mulmod(a, a, mod);
        exp >>= 1;
    }

    return result;
}

bool is_prime(ull n) {
    if (n < 2) return false;

    for (ull p : {2ULL, 3ULL, 5ULL, 7ULL, 11ULL, 13ULL,
                  17ULL, 19ULL, 23ULL, 29ULL, 31ULL, 37ULL}) {
        if (n % p == 0) return n == p;
    }

    ull d = n - 1;
    int r = 0;

    while (d % 2 == 0) {
        d /= 2;
        r++;
    }

    for (ull a : {2ULL, 3ULL, 5ULL, 7ULL, 11ULL, 13ULL,
                  17ULL, 19ULL, 23ULL, 29ULL, 31ULL, 37ULL}) {

        if (a >= n) continue;

        ull x = powmod(a, d, n);

        if (x == 1 || x == n - 1) continue;

        bool composite = true;

        for (int i = 0; i < r - 1; i++) {
            x = mulmod(x, x, n);

            if (x == n - 1) {
                composite = false;
                break;
            }
        }

        if (composite) return false;
    }

    return true;
}

ll next_prime(ll n) {
    ll candidate = n + 1;

    if (candidate <= 2) return 2;
    if (candidate % 2 == 0) candidate++;

    while (!is_prime(candidate))
        candidate += 2;

    return candidate;
}

bool search(int count, ll sum, ll previous, vector<ll>& sequence) {
    if (count == 1) {
        if (sum > previous && is_prime(sum)) {
            sequence.push_back(sum);
            return true;
        }

        return false;
    }

    bool can_use_two = previous < 2;
    bool even_sum_possible = (sum % 2 == count % 2);

    if (can_use_two && !even_sum_possible) {
        if (search(count - 1, sum - 2, 2, sequence)) {
            sequence.push_back(2);
            return true;
        }

        return false;
    }

    if (!can_use_two && !even_sum_possible)
        return false;

    ll lower = max(previous, 2LL);

    for (ll p = next_prime(lower); p * count < sum; p = next_prime(p)) {
        if (search(count - 1, sum - p, p, sequence)) {
            sequence.push_back(p);
            return true;
        }
    }

    return false;
}

int main() {
    int test_cases;
    cin >> test_cases;

    while (test_cases--) {
        ll n;
        cin >> n;

        vector<ll> sequence;

        for (int count = 1; count <= 60; count++) {
            sequence.clear();

            if (search(count, n, 0, sequence))
                break;
        }

        reverse(sequence.begin(), sequence.end());

        for (ll p : sequence)
            cout << p;

        cout << '\n';
    }

    return 0;
}
