# Ep03 Perfect Squares · Recording script

**77 lines in total.** One line = one recording, in this order.
Leave about 0.2 s of silence at the start and end of each take.
Put the files in `record/`, then run `make voice EP=03`.

## Scene 0 · Hook  (7 lines)

- [x] **s0_01** — Perfect Squares. LeetCode number two seventy-nine.
- [x] **s0_02** — The usual solution fills a table with thousands of cells.
- [x] **s0_03** — Mine runs in one millisecond, and beats ninety-eight percent of submissions.
- [x] **s0_04** — The trick is a theorem from 1770.
- [x] **s0_05** — It says the answer is never bigger than four.
- [x] **s0_06** — And a second theorem tells us exactly when it is four.
- [x] **s0_07** — Let's go.

## Scene 1 · Problem  (9 lines)

- [x] **s1_01** — Here is the problem.
- [x] **s1_02** — Given a number n, return the fewest perfect squares that add up to n.
- [x] **s1_03** — Perfect squares are one, four, nine, sixteen, and so on.
- [x] **s1_04** — Take twelve.
- [x] **s1_05** — Twelve is nine plus one plus one plus one. That is four squares.
- [x] **s1_06** — But four plus four plus four is only three squares.
- [x] **s1_07** — So the answer for twelve is three. Taking the biggest square first does not work.
- [x] **s1_08** — Thirteen is nine plus four. Two squares.
- [x] **s1_09** — And n can be as big as ten thousand.

## Scene 2 · Dp  (14 lines)

- [x] **s2_01** — The usual way is dynamic programming.
- [x] **s2_02** — Let dp of i be the fewest squares that add up to i.
- [x] **s2_03** — dp of zero is zero.
- [x] **s2_04** — To build i, pick the last square, j squared. What is left is i minus j squared, and we already know its answer.
- [x] **s2_05** — So dp of i is one plus the smallest dp of i minus j squared, over every square that fits.
- [x] **s2_06** — Let's fill the table.
- [x] **s2_07** — One is one square. Two is one plus one. Three is three ones.
- [x] **s2_08** — Four is a square itself, so one.
- [x] **s2_09** — And so on, cell by cell.
- [x] **s2_10** — For twelve: twelve minus one, twelve minus four, twelve minus nine. The best is eight, plus one square: three.
- [x] **s2_11** — Here is the code.
- [x] **s2_12** — For every number up to n, we try every square that fits.
- [x] **s2_13** — That is n times the square root of n. For ten thousand, about seven hundred thousand steps.
- [x] **s2_14** — In Python, most solutions like this take one to two seconds on LeetCode.

## Scene 3 · Theorems  (25 lines)

- [x] **s3_01** — Let's look at the answers instead of computing them.
- [x] **s3_02** — Here are the answers for every number from one to one hundred.
- [x] **s3_03** — The yellow ones are the perfect squares.
- [x] **s3_04** — Then twos, threes and fours. But look: there is no five. No six. Nothing above four.
- [x] **s3_05** — That is not luck. In 1770, Lagrange proved that every positive whole number is a sum of four squares.
- [x] **s3_06** — So the answer is always one, two, three or four. The only question is which one.
- [x] **s3_07** — Now look where the fours are.
- [x] **s3_08** — Let's put the numbers in rows of eight instead.
- [x] **s3_09** — Seven, fifteen, twenty-three, thirty-one... the fours line up in one column.
- [x] **s3_10** — Those are the numbers that leave a remainder of seven when divided by eight.
- [x] **s3_11** — Why can't they be three squares? Look at squares modulo eight.
- [x] **s3_12** — Any square, divided by eight, leaves zero, one, or four.
- [x] **s3_13** — Add three of those, and you can reach zero, one, two, three, four, five, six. But never seven.
- [x] **s3_14** — So a number with remainder seven can never be three squares. It needs four.
- [x] **s3_15** — But there are three more fours: twenty-eight, sixty, and ninety-two.
- [x] **s3_16** — Twenty-eight is four times seven. Sixty is four times fifteen. Ninety-two is four times twenty-three.
- [x] **s3_17** — Multiplying by four is just doubling the side of every square, so the answer does not change. It works backwards too.
- [x] **s3_18** — So we can divide out every four first.
- [x] **s3_19** — In 1797, Legendre proved this is the whole story: a number needs four squares exactly when it is four to the a, times eight b plus seven.
- [x] **s3_20** — Ones and fours are easy now. What about twos?
- [x] **s3_21** — Two squares means n equals a squared plus b squared.
- [x] **s3_22** — Just try every a up to the square root of n, and check if what is left is a square.
- [x] **s3_23** — Fermat even found the rule behind it: it depends on the primes that leave remainder three when divided by four.
- [x] **s3_24** — And if it is not one, two, or four, it must be three. Lagrange leaves nothing else.
- [x] **s3_25** — That is the whole algorithm.

## Scene 4 · Solution  (12 lines)

- [x] **s4_01** — Here is the code.
- [x] **s4_02** — If n is a perfect square, the answer is one.
- [x] **s4_03** — Then divide out every four.
- [x] **s4_04** — If what is left has remainder seven modulo eight, the answer is four. That is Legendre.
- [x] **s4_05** — Then try every a. If n minus a squared is a square, the answer is two.
- [x] **s4_06** — Otherwise, three. That is Lagrange.
- [x] **s4_07** — No table at all. For ten thousand, about a hundred steps instead of seven hundred thousand.
- [x] **s4_08** — Time: the square root of n. Memory: constant.
- [x] **s4_09** — I submitted it to LeetCode.
- [x] **s4_10** — One millisecond. It beats ninety-eight percent of submissions.
- [x] **s4_11** — Most submissions sit here, between one and two seconds.
- [x] **s4_12** — Same answers, about a thousand times faster.

## Scene 5 · Outro  (10 lines)

- [x] **s5_01** — So, did the math win this time?
- [x] **s5_02** — Yes. Dynamic programming solves every number up to n, just to answer one.
- [x] **s5_03** — The math asks four quick questions about n itself.
- [x] **s5_04** — And it rests on two theorems that are more than two hundred years old: Lagrange's four squares and Legendre's three squares.
- [x] **s5_05** — Here is a fun cousin. Every number is also a sum of at most nine cubes.
- [x] **s5_06** — And only two numbers need all nine: twenty-three and two hundred thirty-nine.
- [x] **s5_07** — This is called Waring's problem, and mathematicians are still working on it today.
- [x] **s5_08** — If you liked seeing two hundred years of math run in one millisecond, subscribe.
- [x] **s5_09** — And tell me in the comments which problem you want to see solved the weird way next.
- [x] **s5_10** — See you in the next one.
