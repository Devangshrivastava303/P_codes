#include <iostream>
#include <vector>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<int> a(n);
        for (int i = 0; i < n; i++) {
            cin >> a[i];
        }
        bool found = false;
        vector<int> check;
        for (int i = 0; i < n && !found; i++) {
            check.clear();
            check.push_back(a[i]);
            for (int j = i + 1; j < n; j++) {
                check.push_back(a[j]);
                if (check.size() == 3) {
                    if (check[0] == check[2]) {
                        found = true;
                        break;
                    }
                    check.erase(check.begin());
                }
            }
        }

        if (found)
            cout << "YES\n";
        else
            cout << "NO\n";
    }
    return 0;
}