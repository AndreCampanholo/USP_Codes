
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

ll largest_prime_factor(ll n) {
    ll largest = 1;

    while (n % 2 == 0) {
        largest = 2;
        n /= 2;
    }

    for (ll i = 3; i * i <= n; i += 2) {
        while (n % i == 0) {
            largest = i;
            n /= i;
        }
    }

    if (n > 1)
        largest = n;

    return largest;
}

int main() {
    int n;

    while (cin >> n) {
        for (int i = 0; i < n; i++) {
            ll number;
            cin >> number;

            cout << largest_prime_factor(number) << '\n';
        }
    }

    return 0;
}
