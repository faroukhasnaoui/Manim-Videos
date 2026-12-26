# LeetCode, the Weird Way: Next-Episode Picks (Ranked)

**Do #935 Knight Dialer next.** The usual solution is an O(n) DP. The math solution goes further: untangle the keypad into an octagon, reduce the 10×10 adjacency matrix to 4×4 using symmetry, and the eigenvalues turn out to be ±√2·φ and ±√2/φ. The golden ratio controls how many phone numbers a knight can dial.\[1\] That gives a named theorem (Cayley–Hamilton / spectral decomposition), an O(n) → O(log n) speedup, a famous Google interview problem, and a visual reveal on par with your mod-8 column in Perfect Squares.

## TL;DR
- **#1: 935 Knight Dialer (Medium).** The usual solution is a DP over 10 digits. The math solution: the knight graph is an 8-cycle plus one bridge, an equitable partition shrinks it to a 4×4 matrix, and the characteristic polynomial x⁴ − 6x² + 4 gives T(n) = 6T(n−2) − 4T(n−4) and eigenvalues √2·φ etc. Complexity drops from O(n) to O(log n) with a 2×2 matrix power. The golden-ratio angle is little known: I found it only in a 2012 Programming Praxis comment.
- **Runners-up, in order:** 365 Water and Jug (Bézout + Mathologer-style billiard table; BFS over up to ~10⁶ states vs one gcd), 1611 Minimum One Bit Operations (the 1,000-year-old Chinese Rings puzzle = inverse Gray code; a 3-line XOR loop on a Hard rated 2345), 1823 Josephus (circle elimination → binary "rotate the leading 1"), 96 Unique BSTs (Catalan via André's reflection), 779 K-th Symbol (Thue–Morse = popcount parity), 1227 Airplane Seat (answer is ½ by a symmetry argument).
- **Avoid as headliners:** 319 Bulb Switcher, 70 Climbing Stairs, 62 Unique Paths, 292 Nim. Their math answers are the standard answers, so they risk feeling like your #3 episode. Poor Pigs (458) is beautiful but has no "traditional DS/algo" solution to contrast against.

## Key Findings

### Ranked shortlist

| Rank | Problem | Diff. | Usual solution | Math solution (named idea) | Real speedup? | Wow visual | Main risk |
|---|---|---|---|---|---|---|---|
| 1 | 935 Knight Dialer | Medium | DP, O(10·n) | Eigenvalues / Cayley–Hamilton → golden ratio; O(log n) | Yes (O(n) → O(log n)) | Keypad untangles into an octagon; φ appears | Matrix power is somewhat known; φ is not |
| 2 | 365 Water and Jug | Medium | BFS/DFS over (a,b) states, O(x·y) | Bézout's identity: target ≤ x+y and gcd divides target; O(log) | Yes (≈10⁶ states → 1 gcd) | Billiard ball bouncing on a parallelogram table | gcd answer is widely known |
| 3 | 1611 Min One Bit Operations | Hard | Recursion/memo DP on bits (BFS impossible for n up to 10⁹) | Inverse Gray code / Chinese Rings (baguenaudier); O(log n) | Yes vs any simulation | Rings coming off the bar = counting down in Gray code | Hard; less traffic |
| 4 | 1823 Josephus (Circular Game) | Medium | Queue simulation, O(n·k) | Josephus recurrence; k=2 closed form = rotate binary left | Small (n ≤ 500) | Sawtooth plot resetting at powers of 2 | Recurrence is the known "optimal" |
| 5 | 96 Unique BSTs | Medium | DP, O(n²) | Catalan C(2n,n)/(n+1) via reflection principle | No measurable gain (n ≤ 19) | Reflecting "bad" lattice paths | Catalan widely known |
| 6 | 779 K-th Symbol in Grammar | Medium | Recursion, O(n) | Thue–Morse: answer = popcount(k−1) mod 2 | Marginal (n ≤ 30) | Fractal string of 0/1 tiles | Short episode |
| 7 | 1227 Airplane Seat Probability | Medium | Recurrence DP, O(n) | Symmetry: seat 1 vs seat n is a fair coin → ½ | O(n) → O(1) | Passengers cascading, coin flip at the end | Too-short answer; disliked problem |

## Details

### #1: 935 Knight Dialer (recommended)

**Problem.** A knight hops on a phone keypad. Count the distinct numbers of length n it can dial, mod 10⁹+7.\[2\] It's a famous interview problem: Alex Golec wrote it up in "Google Interview Questions Deconstructed: The Knight's Dialer" (HackerNoon/Medium, Oct 8, 2018), plus a "Logarithmic Time Edition" follow-up, as one of "my favorite interview questions I used to ask at Google until they were leaked and banned." A third-party mirror lists acceptance at about 45%, and that figure may be stale.\[3\]

**Usual solution.** A DP over the 10 digits: dp[next] = sum of dp[prev] over knight neighbors. O(n) time, O(1) space.\[1\]\[4\] Most editorials then mention matrix exponentiation of the 10×10 adjacency matrix for O(log n) (O(10³·log n) work).\[4\]\[5\]

**The weird-way solution.**
1. **Untangle the graph.** The knight edges are 1–6, 6–7, 7–2, 2–9, 9–4, 4–3, 3–8, 8–1. That is a single **8-cycle**, plus key 0 joined to 4 and 6, which sit at opposite points of the octagon. Key 5 is isolated. Animate the keypad morphing into an octagon with a "diameter" through 0. This is your first wow moment.
2. **Symmetry (equitable partition).** Group the keys as corners {1,3,7,9}, {2,8}, {4,6} and {0}. Every corner has one neighbor in {2,8} and one in {4,6}. Each of 2/8 has two corner neighbors. Each of 4/6 has two corners plus 0. 0 has two neighbors in {4,6}. Per-key counts (x, y, z, w) evolve as x' = y+z, y' = 2x, z' = 2x+w, w' = 2z. A 10×10 matrix collapses to 4×4.
3. **Eigenvalues.** Solving gives λ⁴ − 6λ² + 4 = 0, so λ² = 3 ± √5. Since 3+√5 = 2φ² and 3−√5 = 2/φ², the eigenvalues are **±√2·φ and ±√2/φ**. By Cayley–Hamilton, the totals obey T(n) = 6T(n−2) − 4T(n−4), and the count grows by about √2·φ ≈ 2.288 per hop. Check: 10, 20, 46, 104, 240, 544, 1256. 1256/544 ≈ 2.31 and 544/240 ≈ 2.27, closing in on 2.288. This is the second wow: "the golden ratio is hiding in your phone."
4. **Honesty check.** A golden-ratio closed form for this puzzle was posted by Jan Van lent in a 2012 Programming Praxis comment ("This formula involves the golden ratio (just as for the Fibonacci numbers)").\[6\] So the idea exists, but it is essentially absent from LeetCode editorials, which stop at the 10×10 matrix power.

**Complexity and runtime.** The 2×2 matrix power is O(log n) with tiny constants, versus the usual O(n) loop. n is capped at 5,000 on LeetCode, so the absolute gap is milliseconds.\[2\] Expect a top-percentile Python runtime (I haven't measured it). The speedup is in asymptotics and constants, not seconds, which is the same story as Perfect Squares.

**Verified code sketch (Python).** Hand-checked against n = 1…7 → 10, 20, 46, 104, 240, 544, 1256:\[7\]\[8\]
```python
class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7
        if n == 1:
            return 10
        def mul(A, B):
            return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % MOD,
                     (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % MOD],
                    [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % MOD,
                     (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % MOD]]
        def mpow(M, p):
            R = [[1, 0], [0, 1]]
            while p:
                if p & 1:
                    R = mul(R, M)
                M = mul(M, M)
                p >>= 1
            return R
        # Cayley-Hamilton on x^4 - 6x^2 + 4:  T(n) = 6T(n-2) - 4T(n-4)
        if n % 2 == 0:
            k, s1, s0 = n // 2, 20, 4   # T(2)=20, back-solved seed "T(0)"=4
        else:
            k, s1, s0 = n // 2, 46, 9   # T(3)=46, T(1) without key 5 = 9
        P = mpow([[6, MOD - 4], [1, 0]], k - 1)
        return (P[0][0] * s1 + P[0][1] * s0) % MOD
```

**Manim storyboard.**
- Keypad with the knight hopping and paths fanning out (the DP).
- Edges drawn, then the keypad "relaxes" into an octagon with 0 bridging two opposite vertices.
- Color the four symmetry classes, and watch the 10×10 matrix shrink to 4×4.
- Characteristic polynomial → λ² = 3 ± √5 → φ.
- Bar chart of T(n+1)/T(n) converging to √2·φ.

**Why it beats the others for your series.** It hits all four things you loved in Perfect Squares:
- a real theorem (spectral theory / Cayley–Hamilton);
- a real complexity win;
- a surprise reveal (an octagon, then φ);
- an interview-famous problem.

It also avoids your #3 failure mode, because the math says something the DP never hints at.

### #2: 365 Water and Jug Problem

**Facts.** Medium. LeetCode tags it "Bézout's Lemma", "Euclidean Algorithm" and "Greatest Common Divisor". Constraints are 1 ≤ x, y, target ≤ 10³.\[9\]\[10\] The Die Hard 3/5/4 example is in the problem statement itself.\[11\] A mirror lists acceptance at about 45%.\[9\]

**Usual solution.** BFS over (a, b) states: fill, empty, pour. That's O(x·y) time and space, which means up to about 10⁶ states.\[9\]\[12\]

**Math solution.** Bézout's identity says ax + by = d is solvable exactly when gcd(x, y) divides d. So the answer is `target <= x + y and target % gcd(x, y) == 0`, which runs in O(log min(x, y)).\[12\]\[13\]\[14\]

**Wow visual.** Play billiards on a parallelogram table with sides x and y. The ball's path *is* the pouring sequence: (5,0) → (2,3) → (2,0) → (0,2) → (5,2) → (4,3). Burkard Polster (Monash University) uses this in his "Playing Billiards With Jugs" MTH2132 notes on qedcat.com and in the Mathologer video "How not to Die Hard with Math" (29 May 2015). The method also gives a "graphical method for calculating the greatest common divisor."

**Risk.** The gcd answer is widely known; most write-ups call it "a pure Math problem".\[15\] Your new angle is the billiard table, plus showing why BFS's reachable set is exactly the multiples of gcd.

```python
from math import gcd
class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        return target <= x + y and target % gcd(x, y) == 0
```

### #3: 1611 Minimum One Bit Operations to Make Integers Zero

**Facts.** Hard, zerotrac contest rating 2345 (Weekly Contest 209 Q4).\[16\]\[17\] One mirror lists 78.5% acceptance, which looks suspiciously high for a Hard.\[18\]

**Usual solution.** Bit recursion: 2^k needs 2^(k+1) − 1 operations, plus some careful case analysis.\[19\]\[20\] Brute-force BFS is hopeless because n can be 10⁹.\[16\]\[21\]

**Math solution.** The two allowed operations are exactly the Gray-code step rules. Write n as a Gray code: the answer is its position in the sequence, which is the inverse Gray transform (a prefix XOR).\[16\]\[22\]

**Wow visual.** This is literally the Chinese Rings puzzle (baguenaudier). Ring i can move only if ring i−1 is on and all earlier rings are off. Nine rings take 341 moves.\[23\]\[24\] A chapter in Games of No Chance 5 (MSRI Publications Vol. 70, 2017) notes that the pattern "was rediscovered by Frank Gray in 1947 and patented by Bell Labs in 1953," and that "Gray constructed his coding precisely by the pattern of the Chinese Rings." In binary, 511 (all nine rings on) maps to 341 under inverse Gray, which matches the famous 341-move count.

**Risk.** Lower viewership for a Hard. But it is the best "math beats impossible brute force" story on the list, and it's a strong episode #3 or #4.

```python
class Solution:
    def minimumOneBitOperations(self, n: int) -> int:
        ans = 0
        while n:
            ans ^= n
            n >>= 1
        return ans
```

### #4: 1823 Find the Winner of the Circular Game (Josephus)

**Facts.** Medium, rated 1412, constraints 1 ≤ k ≤ n ≤ 500.\[25\]\[26\]

**Usual solution.** Queue or list simulation, O(n·k) or O(n²).\[27\]\[28\]

**Math solution.** The Josephus recurrence J(n) = (J(n−1) + k) mod n gives O(n) time and O(1) space.\[29\]\[30\] For k = 2 there's the Concrete Mathematics closed form: write n = 2^m + L, and the winner is 2L + 1, i.e. move the leading 1-bit of n to the end. For general k there are O(k log n) algorithms. One is on cp-algorithms. Another is in Takahashi, Manabe & Miyadera's "Maximum Nim and Josephus Problem algorithm" (arXiv:2404.06112, 2024), which links Josephus to "Maximum Nim" and states: "When k ≤ n, the time complexity of our algorithm is O(k log n)."

**Wow visual.** Plot J(n) for k = 2. It's a sawtooth that climbs by 2 and crashes to 1 at every power of 2. Then show the binary rotation.

**Risk.** The O(n) recurrence is what every editorial already calls "the math solution".\[31\] With n ≤ 500 the speedup is invisible. Lead with the k = 2 binary trick and treat general k as the bonus.

```python
class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        w = 0
        for i in range(2, n + 1):
            w = (w + k) % i
        return w + 1
# k = 2 closed form: int(bin(n)[3:] + '1', 2)   e.g. n=5 -> 0b101 -> '01'+'1' -> 3
```

### #5: 96 Unique Binary Search Trees (Catalan via reflection)

**Facts.** Medium. A mirror lists about 64% acceptance and company tags including Amazon, Microsoft, Meta, Oracle and Google.\[32\]\[33\]

**Usual solution.** DP with dp[n] = Σ dp[i]·dp[n−1−i], O(n²).\[33\]\[34\]

**Math solution.** Cₙ = C(2n, n)/(n+1), which is O(n) or a one-liner with `comb`.\[33\]\[35\] Don't just quote the formula; *prove* it with André's reflection principle. Count all lattice paths, then reflect the ones that cross the diagonal so they map one-to-one onto a smaller grid.

**Wow visual.** Paths flipping across the line y = x − 1, then bijections to BSTs, parentheses and triangulations.

**Risk.** There's no runtime story (n ≤ 19), and Catalan is well known. Use it as a beauty episode, not a speed episode.

```python
from math import comb
class Solution:
    def numTrees(self, n: int) -> int:
        return comb(2 * n, n) // (n + 1)
```

### #6: 779 K-th Symbol in Grammar (Thue–Morse)

**Usual solution.** Recursion on halves, O(n).\[36\]

**Math solution.** Row n is a prefix of the Thue–Morse sequence, and the k-th symbol is the parity of the number of 1-bits in k−1. That's O(1) with a popcount.\[36\]\[37\] A mirror lists about 48.7% acceptance.\[38\]

**Visual.** Self-similar 0/1 tiling where each row is the previous row plus its complement.\[39\]

**Risk.** Short and fairly well known. It works best bundled with Gray code (#3) in a "binary magic" mini-arc.

```python
class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        return (k - 1).bit_count() & 1
```

### #7: 1227 Airplane Seat Assignment Probability

**Usual solution.** The recurrence f(n) = 1/n + (n−2)/n · f(n−1), which is O(n).\[40\]\[41\]

**Math solution.** Symmetry: the process ends the moment someone picks seat 1 or seat n, and those two choices are always equally likely. So the answer is ½ for n ≥ 2. Norbert Henze and Günter Last (Karlsruhe Institute of Technology) extend this in "Absent-minded passengers" (arXiv:1809.10192; American Mathematical Monthly, 2019): "the last but one passenger will sit in his assigned seat with probability 2/3. Likewise, the probability is 3/4 for the antepenultimate passenger."

**Risk.** The code is one line, and walkccc marks the problem as net-disliked.\[42\] It works better as a probability-arc teaser than a headliner.

## Series Roadmap (grouped by math topic)

- **Linear algebra / eigenvalues:** 935 Knight Dialer (flagship). Follow-ups in the same style: 70/509/1137 (Fibonacci/Tribonacci via matrix power and Binet). These are too well known to headline, but work as a 60-second callback.
- **Number theory:** 365 Bézout (billiards). Also on your list, not deep-researched here: 172 Factorial Trailing Zeroes (Legendre's formula) and 1201 Ugly Number III (inclusion–exclusion + binary search). 319 Bulb Switcher (divisor-count parity → ⌊√n⌋) is famous but too well known to headline.
- **Binary magic arc:** 1611 (Chinese Rings / Gray code), 779 (Thue–Morse), 89 Gray Code (reflect-and-prefix construction). These make a natural three-episode run.
- **Combinatorics / bijections:** 96 Catalan (reflection principle). 1359 Pickup and Delivery: the closed form (2n)!/2ⁿ comes from "each pickup precedes its delivery with probability ½", but the usual DP is already O(n), so it's not a speed win.\[43\]\[44\] 62 Unique Paths: the binomial C(m+n−2, m−1) beats the O(m·n) DP but is very well known.
- **Probability / information theory:** 1227 (symmetry → ½). 458 Poor Pigs (Hard, ~59% acceptance): each pig is a digit in base (T+1), so you need the smallest p with (T+1)^p ≥ buckets, and the visual is a hypercube of buckets.\[45\]\[46\]\[47\] It has no "traditional" solution to contrast, so frame it as a pure-math special.
- **Recursion and self-similarity:** 1823 Josephus (binary rotation), 754 Reach a Number. For 754, triangular numbers plus parity give an O(√target) loop (or O(1) via the quadratic formula), whereas grandyang reports BFS times out (TLE).\[48\]\[49\] That's a solid "BFS dies, math wins" contrast.

## Recommendations

1. **Next episode: 935 Knight Dialer.** Title idea: "The Golden Ratio Is Hiding in Your Phone Keypad." Structure: DP (2 min) → octagon reveal → 4×4 symmetry matrix → characteristic polynomial → φ → 2×2 matrix power code → submit.
2. **Then 365 Water and Jug (billiards)**, then **1611 Chinese Rings** to open a "binary magic" arc with 779 and 89.
3. **Measure before you claim.** Run your final code on LeetCode and quote the actual runtime percentile. The percentile figures in this report are expectations, not measurements.

## Caveats

- **Popularity data is thin.** LeetCode doesn't expose acceptance or submission counts to scrapers. The acceptance rates quoted (about 45% for 935 and 365, ~64% for 96, ~48.7% for 779, ~59.4% for 458, 78.5% for 1611) come from third-party mirrors that may be stale. Contest ratings (2345 for 1611, 1412 for 1823) come from zerotrac/doocs and are more reliable.\[22\]\[50\]
- **The golden-ratio eigenvalues for Knight Dialer are my own derivation.** They come from the symmetry-reduced recurrence and match the known sequence 10, 20, 46, 104, 240. A 2012 Programming Praxis comment independently gives a φ-based closed form. Verify the code on LeetCode before filming.
- **Runtime wins are modest wherever constraints are small** (935: n ≤ 5,000; 96: n ≤ 19; 1823: n ≤ 500). Only 365 (≈10⁶ BFS states vs one gcd) and 1611 (n up to 10⁹, simulation impossible) have dramatic practical gaps.
- **Several "math" solutions are already the standard editorial answers** (365, 96, 1227, 779). The episode's value there has to come from the *proof visual* (billiards, reflection, coin-flip symmetry), not from the formula itself.

## Sources

1. [935\. Knight Dialer - In-Depth Explanation](https://algo.monster/liteproblems/935)
2. [Knight Dialer - LeetCode](https://leetcode.com/problems/knight-dialer/description/)
3. [935\. Knight Dialer LeetCode solutions in C++ — SpacedLeet](https://spacedleet.vercel.app/solutions/knight-dialer/cpp)
4. [Leetcode 0935. Knight Dialer](https://flykiller.github.io/leetcode/0935)
5. [LeetCode 935 Knight Dialer Solution & Explanation](https://neetcode.io/solutions/knight-dialer)
6. [Knights On A Keypad](https://programmingpraxis.com/2012/01/20/knights-on-a-keypad/)
7. [935\. Knight Dialer](https://grandyang.com/leetcode/935/)
8. [935\. Knight Dialer](https://hao-fu-1.gitbook.io/oj/dynamic_programming_i/zou-ge/knight-dialer)
9. [365\. Water and Jug Problem Solution](https://www.talentd.in/fleetcode/solutions/water-and-jug-problem)
10. [Water and Jug Problem](https://www.educative.io/courses/grokking-coding-interview/water-and-jug-problem)
11. [Water and Jug Problem - LeetCode](https://leetcode.com/problems/water-and-jug-problem/)
12. [Water and Jug Problem](https://www.tutorialspoint.com/practice/water-and-jug-problem.htm)
13. [Massive Algorithms: LeetCode 365 - Water and Jug Problem](https://massivealgorithms.blogspot.com/2016/06/leetcode-water-and-jug-problem.html)
14. [Water and Jug Problem](https://scaleengineer.com/dsa/problems/water-and-jug-problem)
15. [Leetcode 365: Water and Jug Problem](https://baihuqian.github.io/2018-08-13-water-and-jug-problem/)
16. [1611\. Minimum One Bit Operations to Make Integers Zero - LeetCode Wiki](https://leetcode.doocs.org/en/lc/1611/)
17. [leetcode\_problem\_rating/ratings.txt at main · zerotrac/leetcode\_problem\_rating · GitHub](https://github.com/zerotrac/leetcode_problem_rating/blob/main/ratings.txt)
18. [1611\. Minimum One Bit Operations to Zero](https://www.talentd.in/fleetcode/solutions/minimum-one-bit-operations-to-make-integers-zero)
19. [1611\. Minimum One Bit Operations To Make Integers Zero LeetCode Solution - Progiez](https://progiez.com/1611-minimum-one-bit-operations-to-make-integers-zero-leetcode-solution)
20. [1611\. Minimum One Bit Operations to Make Integers Zero - LeetCode Solutions](https://walkccc.me/LeetCode/problems/1611/)
21. [leetcode-cpp-practices/1611. Minimum One Bit Operations to Make Integers Zero.cpp at master · keineahnung2345/leetcode-cpp-practices · GitHub](https://github.com/keineahnung2345/leetcode-cpp-practices/blob/master/1611.%20Minimum%20One%20Bit%20Operations%20to%20Make%20Integers%20Zero.cpp)
22. [leetcode/solution/1600-1699/1611.Minimum One Bit Operations to Make Integers Zero/README\_EN.md at main · doocs/leetcode · GitHub](https://github.com/doocs/leetcode/blob/main/solution/1600-1699/1611.Minimum%20One%20Bit%20Operations%20to%20Make%20Integers%20Zero/README_EN.md)
23. [The Chinese Rings and the Gray Code · Scientific Gems](http://scientificgems.com/gems/gray-code/)
24. [The Nine Linked Rings: China's Mathematical Puzzle That Stumped the World](https://www.huaxiaink.com/en/games/nine-linked-rings-puzzle/)
25. [1823\. Find the Winner of the Circular Game - LeetCode Wiki](https://leetcode.doocs.org/en/lc/1823/)
26. [1823 - Find the Winner of the Circular Game](https://leetcode.ca/2021-06-14-1823-Find-the-Winner-of-the-Circular-Game/)
27. [1823\. Find the Winner of the Circular Game - LeetCode Solutions](https://walkccc.me/LeetCode/problems/1823/)
28. [花花酱 LeetCode 1823. Find the Winner of the Circular Game - Huahua's Tech Road](https://zxi.mytechroad.com/blog/simulation/leetcode-1823-find-the-winner-of-the-circular-game/)
29. [Find the Winner of the Circular Game](https://algomaster.io/learn/dsa/find-the-winner-of-the-circular-game)
30. [Find the Winner of the Circular Game: The Josephus Problem - CodeBricks](https://codebricks.io/blog/find-the-winner-of-the-circular-game)
31. [Find the Winner of the Circular Game](https://algomap.io/question-bank/find-the-winner-of-the-circular-game)
32. [96\. Unique Binary Search Trees Solution](https://www.talentd.in/fleetcode/solutions/unique-binary-search-trees)
33. [96\. Unique Binary Search Trees Solution](https://www.talentd.in/fleetcode/solutions/unique-binary-search-trees?tab=companies)
34. [LeetCode 96. Unique Binary Search Trees · Issue #66 · Woodyiiiiiii/LeetCode · GitHub](https://github.com/Woodyiiiiiii/LeetCode/issues/66)
35. [LeetCode 96: Unique Binary Search Trees](https://gahmed.com/blog/leetcode-96-unique-binary-search-trees/)
36. [779\. K-th Symbol in Grammar - LeetCode Wiki](https://leetcode.doocs.org/en/lc/779/)
37. [LeetCode #779 K-th Symbol in Grammar 第K个语法符号 - 简书](https://www.jianshu.com/p/1de7b6768e73)
38. [779\. K-th Symbol in Grammar Solution](https://www.talentd.in/fleetcode/solutions/k-th-symbol-in-grammar)
39. [779 - K-th Symbol in Grammar](https://leetcode.ca/2018-01-17-779-K-th-Symbol-in-Grammar/)
40. [leetcode/1227. Airplane Seat Assignment Probability.cpp at master · fsq/leetcode · GitHub](https://github.com/fsq/leetcode/blob/master/1227.%20Airplane%20Seat%20Assignment%20Probability.cpp)
41. [Massive Algorithms: LeetCode 1227 - Airplane Seat Assignment Probability](https://massivealgorithms.blogspot.com/2019/11/leetcode-1227-airplane-seat-assignment.html)
42. [1227\. Airplane Seat Assignment Probability - LeetCode Solutions](https://walkccc.me/LeetCode/problems/1227/)
43. [LeetCode 1359 Count all Valid Pickup and Delivery Options Solution & Explanation](https://neetcode.io/solutions/count-all-valid-pickup-and-delivery-options)
44. [leetcode/solution/1300-1399/1359.Count All Valid Pickup and Delivery Options/README\_EN.md at main · doocs/leetcode · GitHub](https://github.com/doocs/leetcode/blob/main/solution/1300-1399/1359.Count%20All%20Valid%20Pickup%20and%20Delivery%20Options/README_EN.md)
45. [458\. Poor Pigs - Solution & Explanation](https://www.talentd.in/fleetcode/solutions/poor-pigs)
46. [458 Poor Pigs](https://blog.siwei.dev/leetcode/458-poor-pigs/)
47. [Poor Pigs](https://algomap.io/question-bank/poor-pigs)
48. [leetcode/solution/0700-0799/0754.Reach a Number/README\_EN.md at main · doocs/leetcode · GitHub](https://github.com/doocs/leetcode/blob/main/solution/0700-0799/0754.Reach%20a%20Number/README_EN.md)
49. [754\. Reach a Number](https://grandyang.com/leetcode/754/)
50. [leetcode/solution/1800-1899/1823.Find the Winner of the Circular Game/README\_EN.md at main · doocs/leetcode · GitHub](https://github.com/doocs/leetcode/blob/main/solution/1800-1899/1823.Find%20the%20Winner%20of%20the%20Circular%20Game/README_EN.md)
