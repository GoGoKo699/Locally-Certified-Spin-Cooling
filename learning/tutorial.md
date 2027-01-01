# Do exact thermal checks on every small group of spins guarantee reliable cooling of an entire register?

Suppose only one spin must finish in its ground state. With three input spins the success subspace has four dimensions. A permutation can put 000, 001, 010 and 100 into those four slots. It has no need to learn the individual string. This is how a closed unitary can concentrate low excitation into selected spins while allowing the untested spins to heat up.

## A pairwise promise can hide a tail

Take three spins with p=1/4. Give 111 probability 1/16, each string of weight one probability 3/16, and 000 probability 6/16. These probabilities sum to one. Each site is excited with probability 4/16 and every specified pair is jointly excited with probability 1/16. Together these facts fix every pair to the product distribution. Yet 111 is four times as likely as under independent preparation. This example illustrates a hidden correlation. The theorem needs much larger shells to obstruct every possible unitary.

## Why the squared polynomial changes

For pairwise checks the standardized weight Z has second moment one. A threshold of order √n can therefore carry probability of order 1/n. With four-site checks, the fourth moment approaches three. Using Z⁴ alone would transfer that three to the tail coefficient. Instead use (Z²−1)². Its leading term is still Z⁴, but its mean approaches two. The same cancellation at every fixed order is the purpose of the monic Hermite square.

The remaining challenge is physical realizability. The adversary cannot choose arbitrary real weights outside the spin ladder. Combining two quadratures gives a positive set of probabilities with enough flexibility to replace continuous nodes by integer shells and solve the local constraints exactly.

[Return to the map](README.md) · [Read the proof](../science/moment-shells.md)
