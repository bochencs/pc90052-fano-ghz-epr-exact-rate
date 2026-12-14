# PC-90052 · Exact Fano GHZ-to-EPR rate

**Result: $R^*=8/9$.** For the product $S$ of seven binary Fano line labels and the product $T$ of the 21 binary pair labels, every complex restriction $S^{\otimes 2n}\ge T^{\otimes m}$ satisfies $9m\le8n$. Independent conversions on the lines approach this bound. Joint processing cannot improve it.

The stronger witness is one seven-party spectral point, simultaneously sharp on all 35 triples. Its construction uses the proofs in OpenAI, *The matrix multiplication exponent is nine fourths* (November 24, 2026), not just the value of the exponent. The finite upper bound also has a direct reduction to positive characteristic that avoids an ultrafilter over complex coefficients.

## Files

- [Proof.md](Proof.md): definitions, proof, characteristic transfer and comparisons with singleton and merged bounds.
- [dependency_audit.md](dependency_audit.md): source fingerprint, exponent occurrence ledger and proof substitutions in [M].
- [verify.py](verify.py): standard-library finite checks. The disk calculations use generating directions of nonnegative cones: the proposed minima and the target expressions are linear on each cone, so equality and the required inequalities on its generators suffice. Distinct residues are represented by distinct symbols, not arithmetic modulo four.
- `SHA256SUMS`: checksums of the four files including this overview.

## Replay

From this directory, with Python 3.8 or later:

```sh
python3 verify.py
shasum -a 256 -c SHA256SUMS
```

The script checks the finite certificates, not the existence of spectral spaces or the network-compression argument. Those are mathematical deductions from [M] documented in the proof and audit. No external manuscript is bundled.
