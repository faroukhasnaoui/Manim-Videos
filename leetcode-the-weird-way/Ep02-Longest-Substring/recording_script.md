# Ep02 Longest Substring · Recording script

**95 lines in total.** One line = one recording, in this order.
Leave about 0.2 s of silence at the start and end of each take.
Put the files in `record/`, then run `make voice EP=02`.

## Scene 0 · Hook  (7 lines)

- [x] **s0_01** — Longest substring without repeating characters. LeetCode number three.
- [x] **s0_02** — Everyone solves it with a sliding window,
- [x] **s0_03** — and almost everyone memorises one line they do not fully understand.
- [x] **s0_04** — Why is that max there?
- [x] **s0_05** — Today, we turn this string into a picture.
- [x] **s0_06** — A staircase, a diagonal, and the gap between them is the answer.
- [x] **s0_07** — Let's go.

## Scene 1 · Problem  (11 lines)

- [x] **s1_01** — Here is the problem.
- [x] **s1_02** — You are given a string s.
- [x] **s1_03** — Find the length of the longest substring that has no repeated characters.
- [x] **s1_04** — Take a, b, c, a, b, c, b, b.
- [x] **s1_05** — a, b, c has no repeats. Length three.
- [x] **s1_06** — But if we stretch it to a, b, c, a, the letter a appears twice. Not allowed.
- [x] **s1_07** — The longest we can get is three, so the answer is three.
- [x] **s1_08** — One trap: a substring must be contiguous.
- [x] **s1_09** — In p, w, w, k, e, w, the answer is w, k, e, of length three.
- [x] **s1_10** — p, w, k, e skips a letter, so it is a subsequence, not a substring.
- [x] **s1_11** — The string can be up to fifty thousand characters long: letters, digits, symbols and spaces.

## Scene 2 · Window  (17 lines)

- [x] **s2_01** — The brute force way: check every substring.
- [x] **s2_02** — There are about n squared over two of them, and checking each one costs up to n more. Too slow.
- [x] **s2_03** — The better idea is a window that slides.
- [x] **s2_04** — Two pointers, left and right, and a set of the letters inside the window.
- [x] **s2_05** — Move right one step at a time, and add the new letter.
- [x] **s2_06** — a, b, c. Window of size three.
- [x] **s2_07** — Now the next letter is a, and a is already in the set.
- [x] **s2_08** — So we shrink from the left until the old a is gone.
- [x] **s2_09** — Then keep going, and remember the best size we have seen.
- [x] **s2_10** — Every letter enters the window once and leaves it once, so this is linear.
- [x] **s2_11** — There is a faster version. Instead of shrinking one step at a time, remember where each letter was last seen,
- [x] **s2_12** — and jump left straight past it.
- [x] **s2_13** — That is the famous line: left equals max of left, and last of ch plus one.
- [x] **s2_14** — Why the max? Try a, b, b, a.
- [x] **s2_15** — At the last a, its old copy is at index zero, but left is already at two.
- [x] **s2_16** — Without the max, left would jump backwards, and the window would contain two b's.
- [x] **s2_17** — So we add a max, and it works. But why does it work? Most people stop here. We will not.

## Scene 3 · Staircase  (28 lines)

- [x] **s3_01** — Let's look at our string differently.
- [x] **s3_02** — Every letter has a previous twin: the last place the same letter appeared.
- [x] **s3_03** — Connect each letter to its twin with an arc.
- [x] **s3_04** — The first a, b and c have no twin, so we give them minus one.
- [x] **s3_05** — This gives us a new array. Call it prev.
- [x] **s3_06** — Now here is the key fact.
- [x] **s3_07** — A window has a repeat exactly when an arc has both ends inside it.
- [x] **s3_08** — We say the twin is trapped.
- [x] **s3_09** — So a window from i to j is valid only if every twin points to the left of i.
- [x] **s3_10** — Now let's turn this into a picture.
- [x] **s3_11** — Put the positions on the horizontal axis, and the prev values on the vertical axis.
- [x] **s3_12** — Every letter becomes a dot.
- [x] **s3_13** — And all dots sit below this diagonal, because a twin always comes earlier.
- [x] **s3_14** — Now choose a start i. Draw a horizontal line at height i.
- [x] **s3_15** — Dots to the left of i are always below it anyway, because they sit under the diagonal.
- [x] **s3_16** — So the rule becomes simple: every dot up to j must stay below the line.
- [x] **s3_17** — And every dot is below the line exactly when the tallest one is.
- [x] **s3_18** — So we only care about the tallest dot so far.
- [x] **s3_19** — Draw it as we move right. It is called the running maximum.
- [x] **s3_20** — It can only go up or stay flat, never down. It is a staircase.
- [x] **s3_21** — Now to make the window as long as possible, we want i as small as possible.
- [x] **s3_22** — The lowest line that clears the staircase sits one step above it.
- [x] **s3_23** — So the best start is the staircase plus one.
- [x] **s3_24** — And the length, j minus the staircase, is the vertical gap between the diagonal and the staircase.
- [x] **s3_25** — Slide along the string, and watch the gap.
- [x] **s3_26** — One, two, three, three, three, three, two, one.
- [x] **s3_27** — The biggest gap is three. That is the answer.
- [x] **s3_28** — The whole problem is: how far can the diagonal get above the staircase?

## Scene 4 · Solution  (19 lines)

- [x] **s4_01** — Now the code.
- [x] **s4_02** — We walk through the string once.
- [x] **s4_03** — A dictionary remembers the last index of every letter, so we know each dot's height.
- [x] **s4_04** — The staircase is the running maximum of those heights.
- [x] **s4_05** — And the answer is the biggest gap.
- [x] **s4_06** — Three lines inside the loop. Linear time.
- [x] **s4_07** — Now look closely.
- [x] **s4_08** — If we call staircase plus one left...
- [x] **s4_09** — this is exactly the sliding window jump.
- [x] **s4_10** — The sliding window was a staircase all along.
- [x] **s4_11** — And the max? It is just the rule that a staircase never goes down.
- [x] **s4_12** — Back to a, b, b, a.
- [x] **s4_13** — The last a has a twin at zero, but the staircase is already at one.
- [x] **s4_14** — That dot is below the staircase, so the staircase stays flat. That is the max doing its job.
- [x] **s4_15** — Time is linear. Memory is the number of distinct characters.
- [x] **s4_16** — One bonus, from the pigeonhole principle.
- [x] **s4_17** — If there are only five different letters, a window of six must repeat one of them.
- [x] **s4_18** — LeetCode strings use at most ninety-five printable characters, so the answer is never more than ninety-five.
- [x] **s4_19** — That means even brute force only has to look ninety-five letters ahead. Linear, with a big constant.

## Scene 5 · Outro  (13 lines)

- [x] **s5_01** — So, is the staircase faster than the sliding window?
- [x] **s5_02** — No. It is the same algorithm.
- [x] **s5_03** — This time, the math did not make the code faster. It explained it.
- [x] **s5_04** — Instead of memorising a max, you can see why it has to be there.
- [x] **s5_05** — Here is one more weird way, just for fun.
- [x] **s5_06** — Give every letter its own prime number. a is two, b is three, c is five.
- [x] **s5_07** — Multiply the primes of a substring.
- [x] **s5_08** — The substring has no repeats exactly when no prime appears twice in that product.
- [x] **s5_09** — That is unique prime factorisation. But the products get huge, so it stays a fun fact.
- [x] **s5_10** — Running maximums like this staircase show up in other problems too, like Trapping Rain Water.
- [x] **s5_11** — If you liked seeing a problem as a picture, subscribe.
- [x] **s5_12** — And tell me in the comments which problem you want to see solved the weird way next.
- [x] **s5_13** — See you in the next one.
