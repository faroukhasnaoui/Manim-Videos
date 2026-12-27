# Engineering Mathematics: series plan

42 topics in 9 series, 84 videos. Each series is one YouTube playlist.

- **Source:** K. A. Stroud with Dexter J. Booth, *Engineering Mathematics*, 7th ed. (2013).
  "Prog." is the programme number in the book and "Page" is its first printed page.
- **One programme = two videos:** a lesson, then an exercises video. Odd episodes are lessons, even
  episodes are exercises.
- **Lessons cover everything in the programme.** Clear explanations matter more than a short video.
- **Exercises are our own.** They practise the same skills as the book, with different numbers and
  situations. Every step is shown and every answer is checked with code.
- **Every lesson** teaches each topic as picture → rule → worked example, and ends with a mind map
  that summarizes it. It then announces the exercises video and asks the question that leads to the
  next lesson.
- **Every series** ends with one big mind map that joins all its lessons.
- **Episode numbers** run straight through, Ep01 to Ep84. The series name goes in `chapter` in
  `episode.toml`.

## YouTube structure (decided 27 December 2026)

One 40 to 60 minute lesson is too long, so a topic is published as several short videos.

- **Main playlist = the part** ("Algebra Foundations"), with every video in order.
- **Topic playlist** ("Arithmetic"), with only that topic's videos. A video can be in both.
- **Numbers:** topic.video. 1.0 is the introduction, the last number is the exercises.
- **Every video** ends with a one-page revision map, also given to students as a PNG. The introduction has the
  course map.
- **Titles:** topic first, series last: `Prime Numbers, HCF and LCM, Explained Visually | Arithmetic 1.2`.
- **When a topic is complete**, all its videos are also joined as one "Full Course" video.
- **Later topics:** 2 to 5 videos of about 8 to 12 minutes. Split only where the subject changes.
- The tables below still count one lesson and one exercises video per topic. The folder stays one per lesson
  (`Ep01-Arithmetic`), and its videos are the `[[videos]]` of `episode.toml`.

| Video | Topic | Scene | Approved | Final 1080p |
|---|---|---|---|---|
| 1.0 | Introduction and course map | 0 | [x] | [x] |
| 1.1 | Integers | 1 | [x] | [x] |
| 1.2 | Factors and primes | 2 | [ ] | [ ] |
| 1.3 | Fractions, ratios and percentages | 3 | [ ] | [ ] |
| 1.4 | Decimals | 4 | [ ] | [ ] |
| 1.5 | Powers and roots | 5 | [ ] | [ ] |
| 1.6 | Standard form and accuracy | 6 | [ ] | [ ] |
| 1.7 | Number systems, and the final summary | 7, 8 | [ ] | [ ] |
| 1.8 | Exercises | Ep02 | [ ] | [ ] |

## Overview

| # | Series | Videos | Episodes |
|---|---|---|---|
| 1 | [Algebra Foundations](#1-algebra-foundations) | 16 | 01-16 |
| 2 | [Functions and Trigonometry](#2-functions-and-trigonometry) | 6 | 17-22 |
| 3 | [Complex Numbers and Hyperbolic Functions](#3-complex-numbers-and-hyperbolic-functions) | 6 | 23-28 |
| 4 | [Linear Algebra](#4-linear-algebra) | 6 | 29-34 |
| 5 | [Differential Calculus](#5-differential-calculus) | 12 | 35-46 |
| 6 | [Sequences and Series](#6-sequences-and-series) | 6 | 47-52 |
| 7 | [Integral Calculus](#7-integral-calculus) | 20 | 53-72 |
| 8 | [Differential Equations](#8-differential-equations) | 6 | 73-78 |
| 9 | [Data and Probability](#9-data-and-probability) | 6 | 79-84 |

## 1. Algebra Foundations

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 01 | 02 | Arithmetic | integers, primes, fractions, decimals, powers, standard form, number systems | F.1 | 3 | [ ] | [ ] |
| 03 | 04 | Introduction to algebra | expressions, powers and logarithms, algebraic fractions, factorization | F.2 | 63 | [ ] | [ ] |
| 05 | 06 | Expressions and equations | transposing formulas, evaluating polynomials, remainder and factor theorems | F.3 | 101 | [ ] | [ ] |
| 07 | 08 | Graphs | graphs of equations, inequalities, absolute values | F.4 | 127 | [ ] | [ ] |
| 09 | 10 | Linear equations | simple equations, simultaneous equations with 2 and 3 unknowns | F.5 | 161 | [ ] | [ ] |
| 11 | 12 | Polynomial equations | quadratic, cubic and fourth-order equations | F.6 | 177 | [ ] | [ ] |
| 13 | 14 | Binomials | factorials, combinations, Pascal's triangle, sigma notation, the number e | F.7 | 195 | [ ] | [ ] |
| 15 | 16 | Partial fractions | simple, repeated and quadratic factors | F.8 | 223 | [ ] | [ ] |

## 2. Functions and Trigonometry

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 17 | 18 | Trigonometry | angles, radians, trigonometric ratios, Pythagoras, identities | F.9 | 243 | [ ] | [ ] |
| 19 | 20 | Functions | functions as rules, inverses, composition | F.10 | 267 | [ ] | [ ] |
| 21 | 22 | Trigonometric and exponential functions | period, amplitude, phase, exponentials and logarithms, odd and even functions, limits | F.11 | 287 | [ ] | [ ] |

## 3. Complex Numbers and Hyperbolic Functions

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 23 | 24 | Complex numbers 1 | the symbol j, arithmetic, Argand diagram, polar and exponential form | 1 | 385 | [ ] | [ ] |
| 25 | 26 | Complex numbers 2 | polar calculations, roots, expansions, loci | 2 | 412 | [ ] | [ ] |
| 27 | 28 | Hyperbolic functions | graphs, inverses, identities, link with trigonometric functions | 3 | 437 | [ ] | [ ] |

## 4. Linear Algebra

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 29 | 30 | Determinants | second and third order, simultaneous equations, consistency, properties | 4 | 459 | [ ] | [ ] |
| 31 | 32 | Matrices | operations, inverse, Gaussian elimination, eigenvalues and eigenvectors | 5 | 489 | [ ] | [ ] |
| 33 | 34 | Vectors | components, vectors in space, scalar and vector products | 6 | 519 | [ ] | [ ] |

## 5. Differential Calculus

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 35 | 36 | Differentiation: the basics | gradients, standard derivatives, product, quotient and chain rules, Newton-Raphson | F.12 | 315 | [ ] | [ ] |
| 37 | 38 | Differentiation: further methods | logarithmic differentiation, implicit functions, parametric equations | 7 | 544 | [ ] | [ ] |
| 39 | 40 | Differentiation applications | inverse functions, maximum and minimum values, points of inflexion | 8 | 562 | [ ] | [ ] |
| 41 | 42 | Tangents, normals and curvature | equation of a line, tangents and normals, centre of curvature | 9 | 583 | [ ] | [ ] |
| 43 | 44 | Partial differentiation 1 | partial derivatives, small increments | 14 | 731 | [ ] | [ ] |
| 45 | 46 | Partial differentiation 2 | rates of change, change of variables | 15 | 752 | [ ] | [ ] |

## 6. Sequences and Series

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 47 | 48 | Sequences | arithmetic, geometric and harmonic sequences, difference equations, limits | 10 | 605 | [ ] | [ ] |
| 49 | 50 | Series 1 | arithmetic and geometric series, sums of powers, convergence tests | 11 | 639 | [ ] | [ ] |
| 51 | 52 | Series 2 | Maclaurin, binomial and Taylor series, L'Hopital's rule | 12 | 663 | [ ] | [ ] |

## 7. Integral Calculus

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 53 | 54 | Integration: the basics | standard integrals, polynomials, partial fractions, areas under curves | F.13 | 353 | [ ] | [ ] |
| 55 | 56 | Integration 1 | linear substitution, integration by parts, partial fractions, trigonometric functions | 16 | 768 | [ ] | [ ] |
| 57 | 58 | Integration 2 | further standard forms and substitutions | 17 | 794 | [ ] | [ ] |
| 59 | 60 | Reduction formulas | building and using reduction formulas | 18 | 821 | [ ] | [ ] |
| 61 | 62 | Integration applications 1 | areas, parametric equations, mean and rms values | 19 | 834 | [ ] | [ ] |
| 63 | 64 | Integration applications 2 | volumes, centroids, length of a curve, surfaces, rules of Pappus | 20 | 851 | [ ] | [ ] |
| 65 | 66 | Integration applications 3 | moments of inertia, second moments of area, centre of pressure | 21 | 873 | [ ] | [ ] |
| 67 | 68 | Approximate integration | integration by series, Simpson's rule | 22 | 902 | [ ] | [ ] |
| 69 | 70 | Polar coordinate systems | polar coordinates, polar curves, applications | 23 | 921 | [ ] | [ ] |
| 71 | 72 | Multiple integrals | double and triple integrals, areas, volumes | 24 | 943 | [ ] | [ ] |

## 8. Differential Equations

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 73 | 74 | First-order differential equations | direct integration, separating variables, integrating factor, Bernoulli's equation | 25 | 968 | [ ] | [ ] |
| 75 | 76 | Second-order differential equations | homogeneous and inhomogeneous equations, particular solutions | 26 | 1004 | [ ] | [ ] |
| 77 | 78 | Introduction to Laplace transforms | the transform, its inverse, solving differential equations | 27 | 1027 | [ ] | [ ] |

## 9. Data and Probability

| Lesson | Exercises | Topic | Main topics | Prog. | Page | Lesson done | Exercises done |
|---|---|---|---|---|---|---|---|
| 79 | 80 | Curves and curve fitting | standard curves, asymptotes, curve sketching, least squares, correlation | 13 | 688 | [ ] | [ ] |
| 81 | 82 | Data handling and statistics | histograms, mean, mode, median, standard deviation, normal curve | 28 | 1045 | [ ] | [ ] |
| 83 | 84 | Probability | combined events, conditional probability, binomial, Poisson and normal distributions | 29 | 1076 | [ ] | [ ] |

## Later: advanced series

Possible topics from Kreyszig, *Advanced Engineering Mathematics*, after these 9 series: vector
calculus, Fourier analysis, partial differential equations, complex analysis, numerical methods.