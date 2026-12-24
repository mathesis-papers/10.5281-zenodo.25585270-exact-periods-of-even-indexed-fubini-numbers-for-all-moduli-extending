Exact periods of even-indexed Fubini numbers for all moduli, extending Volkopat's proof of Provvedi's conjecture
Haobo Ma and Wenlin Zhang
CC BY 4.0

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is included. Run python3 verify.py with Python 3.9 or
later and compare the output to checks.txt.

The recurrence tests cover F_0 through F_826, with an independent Stirling
comparison through F_80. The period tests use positive indices through
413 and moduli through 400. They test every shorter shift on two blocks
starting at the maximum of 1 and the ceilings of half the prime exponents.
The written proofs establish Theorem 1 and Corollary 3 for all parameters.
The Lean result in reference 3 covers the prime period on positive indices.
Reference 4 also covers the uniform difference criterion, as does reference 5.
