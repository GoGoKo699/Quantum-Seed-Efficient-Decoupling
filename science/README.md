# Protecting a qubit with one short seed

One deterministic frame schedule can leave a coherent rotation that grows over all slots. A controller can randomize the Pauli frames and make the process error depend on the sum of squared slot strengths. The question here is how much of that randomization a controller needs when it keeps the same bath throughout the run.

The construction chooses a row of a finite-field array once and reads one Pauli label per slot. Each possible nonidentity Pauli coefficient then carries a distinct sign character. Orthogonality controls a sum of amplitudes when their last positions vary. In the mean amplitude, fixing the middle positions separates the first and last errors into two segments. Cauchy–Schwarz bounds their contribution using the same orthogonality. These two estimates control the interference and population terms of the final tester state.

The seed saving concerns the number of private random bits drawn per run. The number of physical frame operations still grows with the number of slots. The adaptive tester interface uses two ideal Pauli operations per slot to present a corrected qubit at each port. In the idle-memory implementation, adjacent frame updates can be combined. Subdivision trades more control operations for smaller slot strengths when the total interaction is fixed. The implementation analysis quantifies how residual slot errors or correlations between seed and bath can limit that trade.

1. Read the [model](model.md) for the exact control and tester interfaces.
2. Follow the [seed construction](seed.md) and [process proof](process-bound.md) for the attaining protocol.
3. Compare the [entropy converse](converse.md) for protection against error with the [independent-frame comparison](independent-process.md) for reproducing fresh random controls.
4. Read the [seed and accuracy theorem](approximate-frame-randomness.md) for weak slots. Small-bias frames control every output character, and a fresh Bell pair at each port exposes the support needed at high precision.
5. Use the [robustness bounds](control-robustness.md) to account for deviations from ideal controls, and the [verification](../verification/README.md) for finite calculations.

## Which control slots should a leak target?

For unequal slot strengths the worst k-bit disclosure error is governed by the sum of the k largest caps plus √k times the remaining Euclidean norm.

[Read the argument](unequal-slots.md) · [Check the example](../verification/check_unequal_slots.py)

## What a few leaked schedule bits cost

Allow the bath to learn any k bits about the schedule before the run. At fixed total coupling, the [optimal worst-case process error](extension.md) rises from order 1/n with no disclosure to order √(k/n) for 1 ≤ k ≤ n. A bounded-independence construction attains this rate with O(k log₂(1+n/k)) private bits.
