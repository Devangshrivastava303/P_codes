#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
using namespace std;
long long jaibabaki(vector<long long> a) {
    if (a.size() == 1) {
        return a[0];
    } 
    long long highe = LLONG_MIN;
    for (int i = 0; i + 1 < (int)a.size(); i++) {
        vector<long long> a_new;
        for (int j = 0; j < (int)a.size(); j++) {
            if (j == i) {
                a_new.push_back(max(a[i], a[i + 1]) - 1);
            } else if (j != i + 1) {
                a_new.push_back(a[j]);
            }
        }
        highe = max(highe, jaibabaki(a_new));
    }
    return highe;
}
void solve() {
    int n;
    cin >> n;
    vector<long long> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }
    cout << jaibabaki(a) << "\n";
}
int main() {
    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    return 0;
}