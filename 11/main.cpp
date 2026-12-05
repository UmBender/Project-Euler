#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using vi = vector<ll>;
using vvi = vector<vi>;
#define int ll



int32_t main() {
	int n = 20, m = 4;
	vvi g(n, vi(n));
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < n; j++) {
			cin >> g[i][j];
		}
	}
	int mmax = 0;

	for (int i = 0; i < n; i++){ 
		for (int j = 0; j < n; j++) {
			if (i + m <= n && j + m <= n) {
				int acc = 1;
				for (int k = 0; k < m; k++) {
					acc *= g[i + k][j + k];
				}
				mmax = max(mmax, acc);
			}
			if (i + m <= n) {
				int acc = 1;
				for (int k = 0; k < m; k++) {
					acc *= g[i + k][j];
				}

				mmax = max(mmax, acc);
			}
			if (j + m <= n) {
				int acc = 1;
				for (int k = 0; k < m; k++) {
					acc *= g[i][j + k];
				}

				mmax = max(mmax, acc);
			}
			if (i + m <= n && j - m >= -1) {
				int acc = 1;
				for (int k = 0; k < m; k++) {
					acc *= g[i + k][j - k];
				}

				mmax = max(mmax, acc);
			}
		}
	}
	cout << mmax << endl;




}
