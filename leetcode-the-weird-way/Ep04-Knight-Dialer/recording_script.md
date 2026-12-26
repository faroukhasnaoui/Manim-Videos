# Ep04 Knight Dialer · Recording script

**63 lines in total.** One line = one recording, in this order.
Leave about 0.2 s of silence at the start and end of each take.
Put the files in `record/`, then run `make voice EP=04`.

## Scene 0 · Hook  (8 lines)

- [ ] **s0_01** — Knight Dialer. LeetCode number nine thirty-five.
- [ ] **s0_02** — A chess knight hops around a phone keypad. How many numbers can it dial?
- [ ] **s0_03** — The usual solution counts them one hop at a time.
- [ ] **s0_04** — But look inside. Twenty is four times five. One hundred four is eight times thirteen. Five hundred forty-four is sixteen times thirty-four.
- [ ] **s0_05** — Five, thirteen, thirty-four. Those are Fibonacci numbers.
- [ ] **s0_06** — Use them, and the code runs in one millisecond. It beats ninety-nine point eight percent of submissions.
- [ ] **s0_07** — So, why is Fibonacci hiding inside your phone?
- [ ] **s0_08** — Let's go.

## Scene 1 · Problem  (8 lines)

- [ ] **s1_01** — Here is the problem.
- [ ] **s1_02** — A knight moves like in chess: two steps one way, one step sideways.
- [ ] **s1_03** — From one, it can jump to eight, or to six.
- [ ] **s1_04** — And from five, it cannot move at all.
- [ ] **s1_05** — Start on any key, and dial a number of length n. How many different numbers can you get?
- [ ] **s1_06** — Length one: just the ten digits.
- [ ] **s1_07** — Length two: twenty. One for every possible jump.
- [ ] **s1_08** — And n goes up to five thousand, so we keep the answer modulo a big prime.

## Scene 2 · Dp  (8 lines)

- [ ] **s2_01** — The usual way is dynamic programming.
- [ ] **s2_02** — On every key, store how many numbers end there. For length one, that is one each.
- [ ] **s2_03** — For one more jump, each key adds up its neighbours. Key four gets three, nine and zero.
- [ ] **s2_04** — Do it for every key. Length two gives twenty.
- [ ] **s2_05** — Length three, forty-six. Length four, one hundred and four.
- [ ] **s2_06** — Here is the code.
- [ ] **s2_07** — One round for every jump. So for five thousand, about five thousand rounds.
- [ ] **s2_08** — It works, and LeetCode accepts it. But it tells you nothing about the numbers.

## Scene 3 · Octagon  (20 lines)

- [ ] **s3_01** — Let's stop counting, and look at the jumps.
- [ ] **s3_02** — It looks like a mess. So let's untangle it.
- [ ] **s3_03** — Five has no jumps, so it can leave.
- [ ] **s3_04** — Now swap the opposite corners. One with nine, three with seven. And pull zero into the middle.
- [ ] **s3_05** — And the mess is an octagon. One loop of eight keys, with zero as a bridge across it.
- [ ] **s3_06** — Now use the symmetry. One, three, seven and nine all sit in the same kind of place, so they always have the same count. Call it x.
- [ ] **s3_07** — Two and eight share a count, y. Four and six share z. And zero is w.
- [ ] **s3_08** — So ten counts become four. And one jump is just four tiny sums.
- [ ] **s3_09** — Now jump twice. Put the sums inside each other, and look: x and w only need x and w.
- [ ] **s3_10** — That is a two by two matrix: four, one, four, two.
- [ ] **s3_11** — Add the diagonal: six. Take the determinant, eight minus four: four. Remember those two numbers.
- [ ] **s3_12** — The Cayley Hamilton theorem says that a matrix always obeys its own equation. M squared is six M minus four.
- [ ] **s3_13** — Y and z give the same six and four, so the total obeys it too. Six times the answer two steps back, minus four times the answer four steps back.
- [ ] **s3_14** — Check it. Six times one hundred four, minus four times twenty, is five hundred forty-four.
- [ ] **s3_15** — Solve that equation, and you get three plus the square root of five. That is two times the golden ratio squared.
- [ ] **s3_16** — So every two jumps, the count is multiplied by about five point two three six. The golden ratio lives in your phone.
- [ ] **s3_17** — And where there is a golden ratio, there is Fibonacci. Each number is the sum of the two before it.
- [ ] **s3_18** — Take every second one. Five, thirteen, thirty-four. Each is three times the last, minus the one before.
- [ ] **s3_19** — Now double at every step. Three becomes six, one becomes four. It is exactly the keypad's rule.
- [ ] **s3_20** — Same start, same rule. So they are the same numbers, forever.

## Scene 4 · Solution  (12 lines)

- [ ] **s4_01** — So here is the answer for an even length. A power of two, times one Fibonacci number.
- [ ] **s4_02** — For an odd length, it is the same idea with two Fibonacci numbers. Same rule, different start.
- [ ] **s4_03** — Only length one is special, because there, five counts.
- [ ] **s4_04** — Here is the code.
- [ ] **s4_05** — First, length one.
- [ ] **s4_06** — Then Fibonacci, by fast doubling. If you know number k, you can jump straight to number two k.
- [ ] **s4_07** — And at the end, our two formulas.
- [ ] **s4_08** — For five thousand, the usual way needs almost five thousand rounds. Fibonacci needs thirteen.
- [ ] **s4_09** — From n, to log n.
- [ ] **s4_10** — On LeetCode, it takes one millisecond, and beats ninety-nine point eight percent of submissions.
- [ ] **s4_11** — The most common time is around half a second.
- [ ] **s4_12** — And for a billion billion? The usual way would run for thousands of years. This one takes sixty rounds.

## Scene 5 · Outro  (7 lines)

- [ ] **s5_01** — Do you need this to pass LeetCode? Honestly, no. The usual way passes too. It is just slower.
- [ ] **s5_02** — But the usual way only gives you a number. The math tells you what that number is.
- [ ] **s5_03** — A messy keypad became an octagon, then a tiny matrix, then the golden ratio, then Fibonacci.
- [ ] **s5_04** — And the same trick works on other networks too. Find the symmetry, shrink the matrix, and jump ahead.
- [ ] **s5_05** — If you will never look at your phone the same way again, subscribe.
- [ ] **s5_06** — And tell me in the comments which problem you want to see solved the weird way next.
- [ ] **s5_07** — See you in the next one.
