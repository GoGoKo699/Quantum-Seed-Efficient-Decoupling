# Which control slots should a leak target?

Use the [disclosure model](extension.md) with a known nonincreasing rearrangement b₁ ≥ … ≥ bₙ ≥ 0 of physical slot caps, total at most a for a fixed positive a. Sorting labels is only for the estimates. Operations retain their actual order. For 1 ≤ k ≤ n put

    H = Σ_{i≤k} bᵢ,    V = Σ_{i>k} bᵢ².

The optimal worst process distance has order H+√(kV) with constants depending only on a. It interpolates between one dominant exposure and many weak ones, even with a coherent bath and an arbitrary function of the frame schedule disclosed before the run. Indeed H+√(kV) ≤ 2a by bₖ ≤ a/k.

## Drop the largest slots in the estimate

In each hypothetical label experiment of the [moment proof](extension.md) replace the k largest slots by their Pauli identity components. These are contractions. Telescoping costs at most √3 H in vector norm by the sum of the three nonidentity coefficient norms. The remaining expansion has total coefficient budget at most √3 a. The same last-position grouping and 2k-wise independence bound the L^(2k) norm of its nonconstant part by exp(√3 a)(1+√(6k))√V. Taking the maximum over 2^k hypothetical labels adds at most √2. The missing norm of the term with no nonidentity coefficients costs at most Σ bᵢ² ≤ aH+V, absorbed in the claimed scale. Partial trace and comparison of the pure subnormalized outputs give the operational upper bound. The same bounded-independence seed length suffices, without optimizing its constant.

## A matching attack for every schedule

One strategy reveals the signs of the first k Z terms and chooses aligned rotations with exponent magnitudes c bᵢ, where c=min(1,π/(8a)). The plus input and Y readout in the [original attack](extension.md) give order H. If V ≤ 2H²/k this suffices.

Otherwise every remaining squared cap is at most (H/k)² < V/(2k). Partition the tail greedily by accumulating squared weights until V/(2k) and starting another group. Each completed group uses at most V/k, so k groups can be completed. Unused entries may be ignored. For each group independent trial signs give an expected absolute signed sum at least the square root of one third of its squared mass, by the fourth moment calculation for a weighted sign walk. This holds conditional on every schedule. Average over schedules to fix a single collection of trial signs. Reveal the sign of each resulting group sum and choose the corresponding controlled Z rotations. The combined angle lies between zero and π/8 with expectation at least c√(kV/6). The same readout proves the other order. Only one of the two attacks is needed.

For a slot of fixed positive mass and m equally weak remaining slots of fixed total mass, let k grow with k/m tending to zero. Then the weak slots contribute O(k/m) to H and O(√(k/m)) to the tail term. The cost stays of order the exposed mass. The estimate √k times the full Euclidean norm can instead diverge at fixed total budget.

[Run the finite check](../verification/check_unequal_slots.py) · [Project home](../README.md)
