# Engineering Mathematics: series guide

Short rules that keep every episode consistent.

## Audience
- Who: engineering students, engineers and software developers.
- The series starts from zero. A lesson may use only what earlier lessons taught (the order is in
  `docs/SERIES_PLAN.md`).
- If a topic needs another video, say so before it starts, and list it in `prerequisites` in
  `episode.toml`.

## Notation
The two books differ in places. The videos always use this:

| Object | Notation | LaTeX | Notes |
|---|---|---|---|
| Derivatives | y′, y″ | `y'`, `y''` | Kreyszig's style. Say once that y′ means dy/dx (Stroud's style) |
| Separating variables | dy/dx | `\frac{dy}{dx}` | the only place where dy and dx move apart |
| Partial derivatives | ∂u/∂x | `\frac{\partial u}{\partial x}` | |
| Independent variable | t for time, x for position or a pure math example | `t`, `x` | never both for the same thing |
| Constant of integration | C, then C₁, C₂ | `C`, `C_1` | |
| Initial condition | y(0) = y₀ | `y(0) = y_0` | |
| Vectors | bold lowercase **v** | `\mathbf{v}` | |
| Matrices | bold capital **A** | `\mathbf{A}` | square brackets around the entries |
| Imaginary unit | j | `j` | Stroud, electrical engineering and Python use j; Kreyszig uses i. Say so once |
| Natural logarithm | ln | `\ln` | in Python it is `math.log` |
| Laplace transform | F(s) = ℒ{f(t)} | `\mathcal{L}\{f(t)\}` | |

Use SI units, and show the unit of every number that comes from a real system.

## Teaching style
Farouk's full rules are in `HANDOFF.md`, section 2.
- Educational and direct: no hype, no story-style hook, no trailer.
- Cover everything in the book's programme, and explain why each rule works. A long video is fine.
- Each topic: picture, then rule, then worked example, then a common mistake when there is one.
- Show every step that changes the calculation or the equation.
- For a result about a real system, say what it means, and check the units.
- Short, plain sentences that are easy to record.
- Check every result with code before it goes into a video.
- Connect topics with a question, when there is a real one: "We saw [known idea]. But why / how /
  what if [question]? To answer that, we need [new topic]." Don't force it.
- Prerequisites: if a lesson or a topic needs another video, say so before it starts ("To understand
  this well, first watch [lesson]"), show its title on screen, and list it in `prerequisites`.
- Always say and show the name of a theorem, law or method (Pythagoras' theorem, the fundamental
  theorem of arithmetic...).
- No practice questions inside a lesson: the exercises video has them.
- Build every topic so it can be cut into a short (30 to 60 s): it stands alone, starts and ends on a
  clean screen, and uses large, centred visuals. "We saw that..." is its own voice line, outside the
  short. Add a `[[shorts]]` entry for each one in `episode.toml`.

Scenes of a lesson:

| Scene | Content |
|---|---|
| 0 | Why we need this topic, then the mind map |
| 1, 2, ... | One section of the lesson each. It ends on the mind map: its branch lights up with its key rule, then a question leads to the next section |
| last | The complete mind map as a summary, the exercises video, the question that leads to the next lesson, then one natural line about the like button and subscribing (`HANDOFF.md`, rule 22) |

## Book references
Put the exact section used in `book_refs` in `episode.toml`. It appears in the YouTube description.

| Short name | Book, author, edition | Use it for |
|---|---|---|
| Kreyszig | *Advanced Engineering Mathematics*, Erwin Kreyszig, 10th ed., Wiley, 2011 | theory, engineering models, choosing the topic |
| Stroud | *Engineering Mathematics*, K. A. Stroud with Dexter J. Booth, 7th ed., 2013 | step-by-step explanations, prerequisites |

```toml
book_refs = [
  "Kreyszig, Advanced Engineering Mathematics, 10th ed., Section 1.3",
  "Stroud & Booth, Engineering Mathematics, 7th ed., Programme 25",
]
```

- Our PDF copies: PDF page = printed page + 26 (Kreyszig), printed page + 19 (Stroud,
  Part II; the gap is larger in Part I).
- Learn from the books, don't copy them: write our own explanations, examples and figures.

### Where to find each topic

| Topic | Kreyszig | Stroud |
|---|---|---|
| First-order ODEs | Ch. 1 (separable 1.3, linear 1.5) | Programme 25 |
| Second-order ODEs | Ch. 2 (mass-spring 2.4, resonance 2.8, circuits 2.9) | Programme 26 |
| Systems of ODEs | Ch. 4 | - |
| Laplace transforms | Ch. 6 | Programme 27 (introduction) |
| Matrices, linear systems | Ch. 7 | Programmes 4, 5 |
| Eigenvalues | Ch. 8 | Programme 5 |
| Vectors, vector calculus | Ch. 9, 10 | Programme 6 (vectors only) |
| Fourier analysis | Ch. 11 | - |
| Partial differential equations | Ch. 12 | - |
| Complex numbers | Ch. 13 | Programmes 1, 2 |
| Power and Taylor series | Ch. 15 | Programmes 11, 12 |
| Numerical methods | Ch. 19 to 21 | Programme 22 (integration) |
| Probability, statistics | Ch. 24, 25 | Programmes 28, 29 |