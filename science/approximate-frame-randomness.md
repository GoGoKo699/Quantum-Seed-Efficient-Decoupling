# Randomness for approximating independent Pauli frames

Independent frame choices require two random bits at every slot. The [factorial-tail bound](independent-process.md) allows those choices to be correlated at a controlled error and proves that exact reproduction can still require all the bits. Here the target error determines the optimal seed length between those endpoints.

## Accuracy and seed length

Keep the same bath, supplied joint unitaries and adaptive logical ports as in the [process model](model.md). The reference uses fresh uniform Pauli labels. The controller to be compared draws a single private seed and generates its frame sequence. The comparison uses half trace distance of the same tester's accessible outputs, maximized over testers. The bath and the supplied slot dynamics are independent of the chosen seed.

Fix $`0\lt a\le1`$ and require $`\beta_j\le a/n`$ for all $`n\ge2`$ slots. For $`0\lt\epsilon\le a^2/(8n)`$, set

```math
y=\log(1/\epsilon),\qquad
k=\max\{1,\min\{n,\lfloor y/\log n\rfloor\}\}.
```

The smallest number of uniform random bits that guarantees distance at most $`\epsilon`$ is $`\Theta_a(k\log(1+n/k))`$ for sufficiently large $`n`$. The subscript allows constants depending on $`a`$. The upper bound uses Pauli frames. The lower bound allows any open-loop unitary frame ensemble on the data qubit with the same ports and no additional randomness or private quantum memory. All comparisons count the entire per-run seed.

| Required error | Optimal per-run seed order |
| --- | --- |
| $`\epsilon=n^{-c}`$ for fixed $`c>1`$ | $`\Theta_a(\log n)`$ |
| $`\epsilon=e^{-n}`$ | $`\Theta_a(n\log\log n/\log n)`$ |
| $`\log(1/\epsilon)=\Theta(n\log n)`$ | $`\Theta_a(n)`$ |

The approximation concerns the entire process seen at the corrected ports. It uses the weakness of the supplied interactions. The classical distribution on frame words may be far from the uniform product distribution.

## Moderate precision from small bias

### Control the output through character expectations

Fix a tester and purify it and the initial bath as in the [process proof](process-bound.md). Expand each of the $`n`$ joint slots into its four Pauli terms. For a Pauli label string $`u`$, write $`v_u`$ for the seed-independent coefficient vector and $`\chi_u`$ for the product of the signs from conjugation. The final vector for a frame word $`s`$ is $`\sum_u\chi_u(s)v_u`$. Every history has norm bounded by its product of coefficient weights, counting the identity coefficient as a contraction. Thus, with $`L=\sqrt3\sum_j\beta_j`$,

```math
\sum_u\lVert v_u\rVert
\le\prod_j\Big(1+\sum_{p=1}^3 w_{jp}\Big)\le e^L .
```

On the $`2n`$ frame bits, the functions $`\chi_u`$ are distinct characters. For one slot this follows from the four Pauli conjugation signs. Taking products over slots gives the claim for frame words. For the uniform distribution, $`\mathbb E(\chi_u\chi_v)`$ vanishes when $`u\ne v`$ and equals one otherwise. Call a frame distribution $`\eta`$-biased if the absolute expectation of every nontrivial character is at most $`\eta`$. The diagonal terms of the averaged output density operator agree with the reference. For $`u\ne v`$ the difference between the two coefficients of $`\lvert v_u\rangle\langle v_v\rvert`$ is at most $`\eta`$ in absolute value. Its trace norm before multiplication by this coefficient is $`\lVert v_u\rVert\lVert v_v\rVert`$. The triangle inequality followed by reduction to the tester registers gives

```math
d(\mathfrak P_{\eta},\mathfrak P_{\rm iid})
\le\tfrac12\eta\Big(\sum_u\lVert v_u\rVert\Big)^2
\le\tfrac12\eta e^{2L}.
```

The bound is uniform in the retained bath and applies to testers that store outcomes and use them at later ports.

### Generate the frame bits

Set $`\eta=2\epsilon e^{-2\sqrt3 a}`$ and choose $`m=\lceil\log_2((2n-1)/\eta)\rceil`$. Use the [Alon–Goldreich–Håstad–Peralta generator](../references/RELATED_WORK.md#short-schedules-and-hardware). Draw two independent uniform elements $`x,y_0`$ of $`\mathbb F_{2^m}`$. In a fixed binary coefficient basis, output bit $`i`$ as the binary inner product $`\langle y_0,x^i\rangle_2`$, for $`i=0,\ldots,2n-1`$. Use consecutive pairs as the Pauli labels, taking $`x^0=1`$ also at $`x=0`$. To see the bias bound, fix a nonempty parity subset. Addition over the selected powers gives a nonzero polynomial of degree at most $`2n-1`$. The parity has zero sign expectation over $`y_0`$ unless the polynomial vanishes at $`x`$. The probability of such a root is at most $`(2n-1)/2^m\le\eta`$.

This uses $`2m=O_a(\log n+y)`$ seed bits. A fixed polynomial basis requires an irreducible polynomial of degree $`m`$, which can be prepared deterministically by testing candidates once. During a run, generate successive powers with one field multiplication per bit and form a binary inner product of length $`m`$. With elementary binary polynomial multiplication and reduction this costs $`O(nm^2)`$ bit operations. Storage during generation is $`O(m)`$ bits if the controller consumes labels in slot order. These are separate from the frame pulses and seed length.

## Higher precision from exact marginals

For $`2\le t\le n`$, the [factorial-tail bound](independent-process.md#approximation-theorem) gives, for any $`t`$-wise independent uniformly distributed labels,

```math
d(\mathfrak P_t,\mathfrak P_{\rm iid})
\le 2S\sum_{r=t-1}^{\infty}\frac{(2L)^r}{r!},
\qquad S=\sum_j\beta_j^2\le a^2/n .
```

Choose the smallest $`t\ge2`$ for which this upper bound, using $`S=a^2/n`$ and $`L=\sqrt3a`$, reaches the target. Use fresh independent labels if no such $`t\lt n`$ exists. At fixed $`L`$, once $`t\ge 4L+2`$ the consecutive terms after the first have ratio at most one half. The bound $`r!\ge(r/e)^r`$ then gives a tail at most $`2(2eL/(t-1))^{t-1}`$. In particular an order $`O_a(y/\log(e+y))`$ suffices when it lies below the number of slots.

### Build the schedule table

Use the greedy parity-check construction of the linear Gilbert–Varshamov bound. Choose $`m`$ with $`4^m>W`$, where

```math
W=\sum_{j=0}^{t-1}3^j\binom{n-1}{j}.
```

Choose $`n`$ columns in $`\mathbb F_4^m`$ in order. For each new column, exclude every linear combination of at most $`t-1`$ earlier columns, with all selected coefficients nonzero. The empty combination excludes zero. At most $`W`$ vectors are forbidden at any step. Any relation among at most $`t`$ columns would place its last column on the forbidden list. Therefore any $`t`$ columns are linearly independent. A uniform seed vector in $`\mathbb F_4^m`$ mapped to dot products on such a subset is uniform on $`\mathbb F_4^t`$. Its entries generate the labels exactly.

Taking the smallest such $`m`$ uses $`2m=O(t\log(1+n/t))`$ bits, by the binomial sum bound. The table has $`2mn`$ bits and each slot costs $`O(m)`$ field operations during the run. For an explicit setup, mark the forbidden vectors in a Boolean array indexed by $`\mathbb F_4^m`$ and take the first unmarked vector. Enumerating and marking them costs at most $`O(nWtm)`$ elementary field operations and array work. The temporary array has $`4^m=O(W+1)`$ entries. This setup can be expensive at demanding accuracy. The comparison measures per-run randomness with this deterministic setup and storage stated separately.

### Compare the two seed lengths

For $`y\le\sqrt n`$, the small-bias construction uses $`O_a(y+\log n)`$ bits. The accuracy range ensures $`y\ge\log n`$, and in this regime $`\log(1+n/k)=\Theta(\log n)`$, so that cost is $`O_a(k\log(1+n/k))`$. For $`y\ge\sqrt n`$, $`\log(e+y)\ge\tfrac12\log n`$ and the required exact-marginal order, capped at $`n`$, is $`O_a(k)`$. The greedy table therefore gives the same order. If that cap is used, $`k=\Omega_a(n)`$ and the $`2n`$-bit independent scheme also satisfies the bound.

## A lower bound from the Bell output

Take no bath and use the same unitary in every slot,

```math
U=\cos(a/n)I+\frac{i\sin(a/n)}{\sqrt3}(X+Y+Z).
```

Its slot strength is $`\sin(a/n)\le a/n`$. The tester supplies a new half Bell pair in each slot and saves the output with its partner. The four Pauli images of a half Bell pair are orthonormal. Averaging over independent frames removes their cross terms, giving a product of single-slot Bell spectra with probabilities $`1-p,p/3,p/3,p/3`$, where $`p=\sin^2(a/n)`$. The sector with $`j`$ nonidentity labels has dimension and total weight

```math
d_j=3^j\binom nj,\qquad
w_j=\binom nj p^j(1-p)^{n-j}.
```

A deterministic unitary frame schedule acts without a bath or private quantum memory, so the saved output of this tester is pure. For a mixture of $`M`$ schedules, let $`P`$ be the support projector of the mixture, of rank at most $`M`$. The measurement outcome $`I-P`$ is absent for the mixture. For the reference output its probability from the $`j`$-error sector alone is at least $`w_j(1-M/d_j)`$, since all eigenvalues within the sector equal $`w_j/d_j`$ and the sector projector overlaps $`P`$ by at most $`M`$. Thus every sector of weight at least $`2\epsilon`$ requires $`M\ge d_j/2`$. This test uses knowledge of the published ensemble and supplied slots. It has no access to the realized seed.

For sufficiently large $`n`$ at fixed $`a`$, $`p\ge a^2/(2n^2)\ge n^{-3}`$ and $`(1-p)^n\ge1/2`$. For $`j=1`$ this gives $`w_1\ge a^2/(4n)\ge2\epsilon`$. For $`1\le j\le y/(6\log n)`$ the weaker estimate $`w_j\ge\tfrac12n^{-3j}\ge\tfrac12e^{-y/2}`$ also gives $`w_j\ge2\epsilon`$ when $`\epsilon\le1/16`$. Choose $`j=\max\{1,\lfloor\min\{n/2,y/(6\log n)\}\rfloor\}`$. Then $`j=\Theta(k)`$ and $`\binom nj\ge(n/j)^j`$. A $`b`$-bit seed has $`M\le2^b`$, so $`b\ge\log_2(d_j/2)=\Omega(k\log(1+n/k))`$.

The [finite checks](../verification/README.md) enumerate character biases and exact marginals, recover the expected Bell spectrum, and test the sector witness. The proof of the upper bound ranges over all permitted testers.
