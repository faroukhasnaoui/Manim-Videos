# Ep01 Two Sum · Recording script

**125 lines in total.** One line = one recording, in this order.
Leave about 0.2 s of silence at the start and end of each take.
Put the files in `record/`, then run `make voice EP=01`.

## Scene 0 · Hook  (6 lines)

- [x] **s0_01** — Two Sum is the first problem almost everyone solves on LeetCode.
- [x] **s0_02** — And almost everyone solves it the same way, with a hash map.
- [x] **s0_03** — Today, we are going to solve it with polynomials.
- [x] **s0_04** — No searching for partners. Just algebra,
- [x] **s0_05** — and one of the most beautiful algorithms ever invented.
- [x] **s0_06** — Let's go.

## Scene 1 · Problem  (12 lines)

- [x] **s1_01** — Here is the problem.
- [x] **s1_02** — You are given a list of numbers, and a target.
- [x] **s1_03** — Find two numbers in the list that add up to the target, and return their positions.
- [x] **s1_04** — For example, take the list two, seven, eleven, fifteen, with a target of nine.
- [x] **s1_05** — Two plus seven is nine.
- [x] **s1_06** — The two is at index zero, and the seven is at index one.
- [x] **s1_07** — So the answer is zero, one.
- [x] **s1_08** — There are two rules.
- [x] **s1_09** — First, there is exactly one correct answer.
- [x] **s1_10** — Second, you cannot use the same element twice.
- [x] **s1_11** — So if the target were four, you are not allowed to take the two and add it to itself.
- [x] **s1_12** — Keep that second rule in mind. It is going to come back later, in a very unexpected place.

## Scene 2 · Hashmap  (16 lines)

- [x] **s2_01** — The most obvious approach is to try every pair.
- [x] **s2_02** — That works, but with n numbers there are about n squared over two pairs.
- [x] **s2_03** — For ten thousand numbers, that is fifty million checks. Too slow.
- [x] **s2_04** — The standard trick is to walk through the list once.
- [x] **s2_05** — For each number, ask: what number would I need to reach the target?
- [x] **s2_06** — At the seven, I need nine minus seven, which is two.
- [x] **s2_07** — Have I seen a two already?
- [x] **s2_08** — To answer that instantly, we keep a dictionary of every number we have seen, and its index.
- [x] **s2_09** — In Python, that is five lines.
- [x] **s2_10** — For each number, check whether its partner is already in the dictionary.
- [x] **s2_11** — If it is, return both indices.
- [x] **s2_12** — If not, store the number and move on.
- [x] **s2_13** — One pass through the list, so the time is linear.
- [x] **s2_14** — It is fast, it is simple, and it is the answer every interviewer expects.
- [x] **s2_15** — But notice what it is really doing. For every number, it goes looking for a partner.
- [x] **s2_16** — Today, we will find the pair without ever looking for a partner.

## Scene 3 · Generating  (31 lines)

- [x] **s3_01** — Here is a rule you learned in school.
- [x] **s3_02** — When you multiply powers of x, the exponents add.
- [x] **s3_03** — x squared, times x to the seventh, is x to the ninth.
- [x] **s3_04** — Two plus seven is nine.
- [x] **s3_05** — Two Sum is a problem about adding.
- [x] **s3_06** — And multiplication of powers secretly does addition for us.
- [x] **s3_07** — So here is the idea: hide every number inside an exponent, and let multiplication do the adding.
- [x] **s3_08** — Our list becomes a polynomial.
- [x] **s3_09** — P of x equals x squared, plus x to the seventh, plus x to the eleventh, plus x to the fifteenth.
- [x] **s3_10** — This is called a generating function.
- [x] **s3_11** — It is a way of storing a list of numbers as a polynomial, where every number lives in an exponent.
- [x] **s3_12** — Now, multiply P by itself.
- [x] **s3_13** — Every term meets every other term.
- [x] **s3_14** — Look at this table. Each cell is a pair of numbers from our list, and the exponent in that cell is their sum.
- [x] **s3_15** — Two meets seven, and makes x to the ninth.
- [x] **s3_16** — Seven meets eleven, and makes x to the eighteenth.
- [x] **s3_17** — Every possible pair, all at once.
- [x] **s3_18** — Collect the like terms, and here is P squared.
- [x] **s3_19** — Now look for our target, x to the ninth.
- [x] **s3_20** — There it is, with a coefficient of two.
- [x] **s3_21** — Two plus seven, and seven plus two.
- [x] **s3_22** — The coefficient of x to the target counts the pairs that reach the target.
- [x] **s3_23** — If there were no x to the ninth, no pair would work.
- [x] **s3_24** — But wait. Filling this table is still n times n work.
- [x] **s3_25** — Did we just rebuild brute force with extra steps?
- [x] **s3_26** — Here is the twist.
- [x] **s3_27** — There is an algorithm called the Fast Fourier Transform, or F F T, that multiplies two polynomials without filling the table.
- [x] **s3_28** — Instead of multiplying term by term, it evaluates both polynomials at special points called roots of unity, multiplies those values, and converts back.
- [x] **s3_29** — If the largest exponent is R, this takes about R log R steps.
- [x] **s3_30** — How the F F T works deserves a whole video of its own.
- [x] **s3_31** — For today, think of it as a very fast polynomial multiplier.

## Scene 4 · Solution  (42 lines)

- [x] **s4_01** — We can now tell whether a pair exists.
- [x] **s4_02** — But there are still two problems.
- [x] **s4_03** — First, the rule that we cannot use the same element twice.
- [x] **s4_04** — And second, LeetCode wants the indices, not a count.
- [x] **s4_05** — Let's use a new example: the list three, two, four, with a target of six.
- [x] **s4_06** — P of x is x cubed, plus x squared, plus x to the fourth.
- [x] **s4_07** — In P squared, the coefficient of x to the sixth is three.
- [x] **s4_08** — Two plus four. Four plus two. And three plus three.
- [x] **s4_09** — But that last one uses the element three, added to itself.
- [x] **s4_10** — Remember the second rule? Here it is, hiding on the diagonal of our table.
- [x] **s4_11** — The diagonal is exactly where an element meets itself.
- [x] **s4_12** — So we subtract it.
- [x] **s4_13** — Three minus one leaves two: one real pair, counted in both orders.
- [x] **s4_14** — Now, the indices.
- [x] **s4_15** — Here is the clever part. We build a second polynomial, called Q, where every term is multiplied by its index.
- [x] **s4_16** — Three sits at index zero. Two sits at index one. Four sits at index two.
- [x] **s4_17** — So Q of x is zero times x cubed, plus one times x squared, plus two times x to the fourth.
- [x] **s4_18** — Now multiply P by Q, and look only at x to the sixth.
- [x] **s4_19** — x squared, times two x to the fourth, gives two.
- [x] **s4_20** — x to the fourth, times one x squared, gives one.
- [x] **s4_21** — And the diagonal, x cubed times zero x cubed, gives zero, which we subtract anyway.
- [x] **s4_22** — Two plus one is three.
- [x] **s4_23** — Notice what happened.
- [x] **s4_24** — The pair appears twice, once in each order, and each time it contributes the index of one of its two elements.
- [x] **s4_25** — So the coefficient is exactly i plus j. The sum of the two answer indices.
- [x] **s4_26** — If i plus j equals three, then every i forces its partner.
- [x] **s4_27** — j has to be three minus i.
- [x] **s4_28** — So we scan once.
- [x] **s4_29** — i equals zero gives j equals three, which is out of range.
- [x] **s4_30** — i equals one gives j equals two.
- [x] **s4_31** — And two plus four is six.
- [x] **s4_32** — The answer is one, two.
- [x] **s4_33** — We never searched for a partner. The polynomial told us where it was.
- [x] **s4_34** — Now, the Python.
- [x] **s4_35** — One detail first: exponents cannot be negative, but our numbers can be.
- [x] **s4_36** — So we shift everything up by the smallest number.
- [x] **s4_37** — A value a becomes the exponent a minus the minimum.
- [x] **s4_38** — And the target shifts by twice the minimum, because a pair adds two shifted numbers.
- [x] **s4_39** — Then we build P and Q as NumPy arrays, where position k holds the coefficient of x to the k.
- [x] **s4_40** — We multiply them with the F F T.
- [x] **s4_41** — We read the coefficient at the target, subtract the diagonal, and that gives us i plus j.
- [x] **s4_42** — One last scan, and we have our answer.

## Scene 5 · Outro  (18 lines)

- [x] **s5_01** — So, is this faster than the hash map?
- [x] **s5_02** — Honestly, no.
- [x] **s5_03** — The hash map is linear in the length of the list.
- [x] **s5_04** — Our method costs about R log R, where R is the range of the values: the gap between the smallest and the largest number.
- [x] **s5_05** — When the numbers are close together, that is great.
- [x] **s5_06** — It easily beats the n squared brute force, which is exactly the follow-up question LeetCode asks.
- [x] **s5_07** — But LeetCode allows numbers up to one billion, positive or negative.
- [x] **s5_08** — Then R is two billion, and our polynomial would need two billion coefficients.
- [x] **s5_09** — That does not fit in memory.
- [x] **s5_10** — So the version I submitted falls back to the hash map when the range is huge.
- [x] **s5_11** — The math does not always win.
- [x] **s5_12** — But it changes how you see the problem.
- [x] **s5_13** — Two Sum is not really about searching. It is about multiplication.
- [x] **s5_14** — And this exact idea, turning sums into products of polynomials,
- [x] **s5_15** — is how people attack much harder problems, like Three Sum, subset sum, and counting the ways to roll a total with dice.
- [x] **s5_16** — If this changed the way you think about Two Sum, subscribe.
- [x] **s5_17** — And tell me in the comments which LeetCode problem you want to see solved the weird way next.
- [x] **s5_18** — See you in the next one.
