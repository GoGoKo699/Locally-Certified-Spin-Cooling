# When thermal marginal tests certify only polynomial cooling reliability

**Do exact thermal checks on every small group of spins guarantee reliable cooling of an entire register?**

Joint failure decays exponentially for a product input at a fixed rate below the entropy limit. Matching every local test on 2r spins still permits a much hotter, strongly correlated component. A single basis permutation achieves the best possible large-system guarantee for that larger input class.

**If every 2r-spin marginal is exactly thermal and independent, the worst probability of failing to cool a positive subcapacity fraction jointly is asymptotic to an explicit constant times n⁻ʳ.**

The target is simultaneous ground occupation of all m designated spins after an arbitrary closed global unitary. For excitation probability p, rate R=m/n in the limit and binary entropy h, choose p<q<1/2 with h(q)=1−R. The sharp coefficient of n⁻ʳ is r! times [p(1−p)/(q−p)²]ʳ. The result charges the number of supplied spins. It assumes work and global control are available.

## Read and reproduce

- [Model and result](science/README.md) · [Matching a Hermite tail bound with an integer shell](science/moment-shells.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
