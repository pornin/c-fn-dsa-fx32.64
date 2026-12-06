# Research contract C512-Q8-v1 (not a deployment approval)

Degree 512 only; q=12289. Baseline is tag `upstream-10e9c03`. Public keys, verification, standard low-RAM signing and signing stream are unchanged. Only **which ordinary NTRU candidate is accepted** changes. Do not mix with expanded signing, KRM, MRM, or a reconstructed sampler using different rounding. An independently ported signer needs byte equivalence before sharing a secret/domain.

## Keygen and deterministic certificate

Start ONE SHAKE256(seed) stream. Sample f using `KGDist_512`: take a little-endian 16-bit word u per coefficient, magnitude = count of table entries strictly greater than u>>1, negate if u is odd. Redraw only the last coefficient until parity is odd. Restart at f without drawing g if f is not invertible mod q. Sample g the same way. Keep upstream's integer squared norm (<16823), fixed-point orthogonal norm and NTRU solve (including solution coefficient bounds). On each solved candidate use the following additional certificate. On ANY rejection resume at the next f on the SAME stream, no padding, skipping, reseeding, retry counter, extra SHAKE or consumption by the filter. All bounds below include equality. Use the first passing candidate. This is a profile of the candidate law, not the paper authors' precise key distribution.

For each odd k=1,3,...,511 and p=f,g,F,G, compute integer real and imaginary sums A,B: at coefficient j multiply p[j] by the nearest integer to 2^24 cos(2πkj/1024) or 2^24 sin(2πkj/1024), respectively. No further rounding during summation. Conjugate roots need not be visited. For each v=abs(A),abs(B) enclose its component magnitude scaled by 256 using

    l = floor(max(v - 32768, 0) / 65536)
    u = ceil((v + 32768) / 65536)

Let Lp be sum of the two squared l's, Up sum of the squared u's. Write S=65536, Dlo=Lf+Lg, Dhi=Uf+Ug. Require at EACH root:

    Uf, Ug <= 255^2*S; UF, UG <= 3500^2*S
    q*S <= 16*Dlo; Dhi <= 16*q*S
    UF + UG <= 24^2 * Dlo

Also require sum over the 256 roots of ceil(q^2*S^2 / Dlo) <= 256*16822*S (reject a zero denominator). These are the normative integer decisions, not a floating-point tolerance or an exact-real threshold comparison. Reason: each Q24 component error is at most 512*128/2=32768 integer units. Squared magnitudes in units S are enclosed. Cauchy-Schwarz bounds the root multiplier by sqrt((|F|²+|G|²)/D), D=|f|²+|g|². Parseval bounds the ordinary dual squared norm by the average q²/D. The integer test is sufficient, deliberately not necessary. Norms mean complex moduli, unnormalized evaluation. Use the paper's tighter 255,4,3500,24; the artifact's 256,4,4096,32 do not certify them.
