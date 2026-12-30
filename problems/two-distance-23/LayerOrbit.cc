// Generate representatives for the two tests in Section 10.
// Compile with c++ -O3 -std=c++17. LeechVerify.py provides the input.
#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <vector>

using Mask = unsigned long long;
using Permutation = std::array<unsigned char, 56>;
constexpr Mask bit(int i) { return Mask(1) << i; }

// For each ordered pair (i,j), the subgroup elements mapping it
// to (0,1) or (0,2). Neighbors of 0 include 1 and exclude 2.
std::vector<Permutation> pairs[56][56];
std::array<Mask, 56> neighbors{};
std::array<int, 56> labels;

Mask representative(Mask s) {
    if ((s & (s - 1)) == 0) return 1;
    int points[56], size = 0;
    for (Mask z = s; z; z &= z - 1) points[size++] = __builtin_ctzll(z);
    bool edge = false;
    for (int j = 0; j < size; j++) {
        if (neighbors[points[j]] & s) edge = true;
    }
    Mask best = 0;
    for (int i = 0; i < size; i++) {
        const int a = points[i];
        Mask z = (s ^ bit(a)) & (edge ? neighbors[a] : ~neighbors[a]);
        while (z) {
            const int b = __builtin_ctzll(z);
            z &= z - 1;
            for (const auto &p : pairs[a][b]) {
                Mask u = 0;
                for (int k = 0; k < size; k++) u |= bit(p[points[k]]);
                // Prefer the set containing the first differing element.
                const Mask y = u ^ best;
                if (y & -y & u) best = u;
            }
        }
    }
    return best;
}

void generate(int count, int marked) {
    const int words = (count + 63) / 64;
    // masks[i] lists the eligibility sets containing point i.
    std::vector<std::vector<Mask>> masks(56, std::vector<Mask>(words));
    for (int j = 0; j < count; j++) {
        Mask m;
        std::cin >> m;
        for (Mask t = m; t; t &= t - 1)
            masks[__builtin_ctzll(t)][j / 64] |= bit(j % 64);
    }
    std::set<Mask> reps = {0};
    for (int size = 1; size <= 9; size++) {
        std::set<Mask> next;
        for (Mask s : reps) {
            std::vector<Mask> old(words, ~Mask(0));
            for (Mask z = s; z; z &= z - 1) {
                int j = __builtin_ctzll(z);
                for (int k = 0; k < words; k++) old[k] &= masks[j][k];
            }
            for (int j = 0; j < 56; j++) {
                if (s & bit(j)) continue;
                int n = 0;
                for (int k = 0; k < words && n < 8; k++)
                    n += __builtin_popcountll(old[k] & masks[j][k]);
                if (n >= 8) next.insert(representative(s | bit(j)));
            }
        }
        reps.swap(next);
        std::cerr << marked << " size " << size << " reps " << reps.size() << '\n';
    }
    for (Mask s : reps) {
        std::cout << marked;
        for (Mask z = s; z; z &= z - 1)
            std::cout << " " << labels[__builtin_ctzll(z)];
        std::cout << '\n';
    }
}

int main() {
    int group, marked, unmarked;
    std::cin >> group >> marked >> unmarked;
    for (int &i : labels) std::cin >> i;
    for (int j = 0; j < group; j++) {
        Permutation p;
        int inverse[56] = {};
        for (int i = 0; i < 56; i++) {
            int x;
            std::cin >> x;
            p[i] = x;
            inverse[x] = i;
        }
        pairs[inverse[0]][inverse[1]].push_back(p);
        pairs[inverse[0]][inverse[2]].push_back(p);
        neighbors[inverse[0]] |= bit(inverse[1]);
    }
    for (int i = 0; i < 56; i++) {
        if (__builtin_popcountll(neighbors[i]) != 10) return 1;
        for (int j = 0; j < 56; j++)
            if (i != j && pairs[i][j].empty()) return 2;
    }
    generate(marked, 1);
    generate(unmarked, 0);
    return std::cin ? 0 : 3;
}
