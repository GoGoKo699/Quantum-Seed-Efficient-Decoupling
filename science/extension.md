# What a few leaked schedule bits cost

## Disclosure model and result

Keep the [logical ports and process distance](model.md). A private classical seed selects n ideal Pauli frames. Before the first interaction the bath receives a classical label taking at most 2ᵏ values, chosen by any function of the schedule. The public schedule distribution is known. The initial bath state and joint unitary sequence can depend on the label, but have no further access to the seed. The tester has its own input, reference and adaptive operations, independent of the seed. No protected bypass is available to the controller.

For each label require β_t ≤ a/n in every slot in the Pauli coefficient norm of the model, with fixed a > 0. The bath may keep the label and other quantum memory. Equivalently it can employ unitaries controlled by a classical register. For the common controlled implementation one may impose the same norm bound on the whole controlled unitary, since the lower examples satisfy that stronger bound and the upper bound only needs the branch bounds.

Take the infimum over Pauli schedule distributions of the worst operational error, maximizing over allowed disclosures and interactions. The error compares the accessible state **averaged over schedules** to ideal identity wires. As a function of n this minimax error has order

- Θ_a(1/n) for k = 0,
- Θ_a(√(k/n)) uniformly for integers 1 ≤ k ≤ n.

The bit budget limits the alphabet, not mutual information. Bits may be functions of the whole schedule. The statement does not address a quantum side register, or a second leak chosen adaptively after observing the process. The [distributional leakage estimate](control-robustness.md) applies to another type of information constraint. A single balanced bit can already be far from independent in total variation.

## 1. A bound for each hypothetical label

Fix the tester and one label l. Use that label's entire interaction sequence for **every** seed in a hypothetical experiment. The schedule in this calculation has its original distribution, with no conditioning on receiving l. Purify and expand the output as in the [process proof](process-bound.md),

    v_l = v_(0,l) + Δ_l.

Here the degree-zero term is the ideal pure tester output times a bath vector whose squared norm lies in [1−S_l,1], where S_l = Σ β_t² ≤ a²/n. In particular tracing out the bath leaves the ideal state times this norm squared. The deviation Δ_l consists of terms with at least one nonidentity Pauli.

First assume independent uniform frames. Group expansion terms by all nonidentity slots and labels **except the last one**. Fix such a prefix and let W be the product of its coefficient norms. Its common prefix sign has modulus one and disappears from the norm. What remains is a vector sum

    Z = Σ_t Σ_(p=1,2,3) χ_tp v_tp,     ‖v_tp‖ ≤ W w_tp,

where t runs after the prefix, χ_tp is the sign acquired by Pauli p under frame conjugation, and w_tp is its bath coefficient norm. Each vector is fixed independently of the seed. This includes the tester isometries that store all adaptive decisions coherently. Orthogonality of the signs gives E‖Z‖² ≤ W² S_l. Changing frame t changes ‖Z‖ by at most 2W Σ_p w_tp ≤ 2√3 W β_t. The bounded differences inequality gives

    Pr(‖Z‖ ≥ W√S_l + u) ≤ exp(−u²/(6 W² S_l))

when the denominator is positive. Zero weights give the trivial case. Integrating this tail, the 2k-th moment of the positive excess is at most (6 W² S_l)ᵏ k!. Consequently its L^(2k) bound and the mean term give

    (E‖Z‖^(2k))^(1/(2k)) ≤ (1+√(6k)) W √S_l.

For uniform 2k-wise independent frames this same last estimate holds **exactly by moment matching**. Expand the k-th power of the squared vector norm. Every monomial refers to at most 2k distinct slots. Prefix signs have already canceled, regardless of prefix length. When 2k ≥ n use independent uniform frames.

Sum by the triangle inequality in L^(2k). The sum of prefix weights, including the empty prefix, is at most Π_t(1+Σ_p w_tp) ≤ exp(√3 a). Therefore for every hypothetical label

    (E‖Δ_l‖^(2k))^(1/(2k)) ≤ (1+√(6k)) exp(√3 a) a/√n.

## 2. Allow the adversary to select the label

For each realized seed the actual deviation is bounded by max_l ‖Δ_l‖. Upper-bound the 2k-th power of this maximum by the sum of the powers. Taking expectation and the root costs only (2ᵏ)^(1/(2k)) = √2 relative to the preceding estimate. This also handles a randomized choice among the labels. Conditional frame distributions need not be uniform.

The half trace norm between the outer products of two vectors of norms at most one is at most their Euclidean distance, by expanding their difference into two rank-one terms. By discarding the bath, averaging over the seed and accounting for the missing squared norm of v_(0,l), the process error is at most

    √2 (1+√(6k)) exp(√3 a) a/√n + a²/(2n),

capped at one. All bounds are independent of the tester and bath dimensions.

### How much private randomness is sufficient?

Using all 2n independent frame bits always works. For a shorter existence construction let r = min(2k,n). Generate the 2n frame bits by a fixed binary linear map from m independent uniform bits. A nonzero XOR of output bits involving at most r slots must be nonzero as a linear form. There are

    L = Σ_(j=1,…,r) binom(n,j) 3ʲ

such XORs, since each used slot offers three nonzero binary coefficient pairs. For a uniformly sampled binary matrix each fails with probability 2^(−m). Choose m = ceil(log₂(L+1)), or use 2n independent bits if that is shorter. The union bound gives a successful public map. For any r slots the corresponding rows are independent, giving uniform independent frames there. The usual binomial sum bound gives m = O(k log₂(1+n/k)), also when k is a fixed fraction of n. One may find the matrix by exhaustive search before sampling seeds. This counts seed bits and makes no efficient search claim. It gives no necessity result for this particular seed length.

## 3. One leak bit per group can align errors

Fix **any** distribution of Pauli schedules. Denote its signs on Z by χ_t. Partition the slots into k groups G of sizes floor(n/k) or ceil(n/k). There exist fixed signs b_t such that

    E_schedule Σ_G |Σ_(t∈G) b_t χ_t| ≥ c √(nk).

To prove it, first choose the b_t independently and fairly. Conditional on any schedule the sum on a group of size m is a fair sign walk S with second moment m and fourth moment 3m²−2m. Interpolation gives E|S| ≥ √(m/3). Each group has size at least n/(2k), and averaging proves the existence claim with c = 1/√6.

Disclose the sign l_G of each group sum, using +1 on ties. On slot t of that group use the rotation exp(−i α b_t l_G Z/n), with α = min(a,π/8). Even with coherent control by the bath label the slot strength is sin(α/n) ≤ a/n. With identity tester operations between slots, the corrected rotation angle in the exponent is

    θ = (α/n) Σ_G |Σ_(t∈G) b_t χ_t| ∈ [0,α].

Prepare plus and measure Y. Its expectation is E sin(2θ) ≥ 4 Eθ/π, while the ideal value is zero. The half trace distance is at least half the difference. This gives the required lower order even with a tester that never sees the disclosed bits.

Without a leak the upper bound O_a(1/n) follows from the independent-seed process estimate. For the lower bound use fresh, initially independent bath sign registers to control rotations exp(±i α Z/n) with equal probabilities. Any frame signs leave the averaged X expectation at cos(2α/n)ⁿ for a plus input. Its deviation from one is Θ_a(1/n). The two regimes therefore differ already at a one-bit disclosure.

The ingredients include McDiarmid's bounded differences inequality (*On the method of bounded differences*, 1989) and the [Pauli expansion](process-bound.md). The extra step is to control all possible bath responses in a single higher moment before the leak is selected. Run `python verification/check_extension.py` for finite sign and moment checks with Python 3.
