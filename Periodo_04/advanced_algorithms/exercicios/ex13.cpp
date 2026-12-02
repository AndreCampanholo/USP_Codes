
#include <bits/stdc++.h>
using namespace std;

bool is_relevant(unsigned char c) {
    return (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9');
}

vector<char> sort_by_frequency(const string& s) {
    int freq[256] = {};
    int first[256];

    fill(first, first + 256, -1);

    for (int i = 0; i < s.size(); i++) {
        unsigned char c = s[i];

        if (!is_relevant(c)) continue;

        freq[c]++;

        if (first[c] == -1)
            first[c] = i;
    }

    vector<char> chars;

    for (int i = 0; i < 256; i++) {
        if (freq[i] > 0)
            chars.push_back((char)i);
    }

    sort(chars.begin(), chars.end(), [&](char a, char b) {
        unsigned char x = a;
        unsigned char y = b;

        if (freq[x] != freq[y])
            return freq[x] > freq[y];

        return first[x] < first[y];
    });

    return chars;
}

string read_line() {
    string s;
    getline(cin, s);

    if (!s.empty() && s.back() == '\r')
        s.pop_back();

    return s;
}

int main() {
    int t;
    cin >> t;
    cin.ignore();

    while (t--) {
        string reference = read_line();

        while (reference.empty())
            reference = read_line();

        string encrypted = read_line();

        vector<char> ref_order = sort_by_frequency(reference);
        vector<char> enc_order = sort_by_frequency(encrypted);

        char mapping[256];

        for (int i = 0; i < 256; i++)
            mapping[i] = (char)i;

        for (int i = 0; i < enc_order.size() && i < ref_order.size(); i++) {
            mapping[(unsigned char)enc_order[i]] = ref_order[i];
        }

        string result;

        for (unsigned char c : encrypted) {
            if (is_relevant(c))
                result += mapping[c];
            else
                result += c;
        }

        cout << result << "\n\n";
    }

    return 0;
}
