# Formulation used by the corrected code

## Weight and displacement/stress analysis

The structural weight is

\[W(\mathbf A)=\rho\sum_{e=1}^{n_e}L_e A_{g(e)}.\]

For each load case \(\ell\), free displacements are computed from

\[\mathbf K_{ff}(\mathbf A)\mathbf u_f^{(\ell)}=\mathbf F_f^{(\ell)},\qquad
\mathbf K_e={E A_{g(e)}\over L_e}\mathbf b_e^T\mathbf b_e,\]

where \(\mathbf b_e=[-n_x,-n_y,( -n_z ),n_x,n_y,(n_z)]\) for a
2D (or 3D) truss bar. Axial stress is

\[\sigma_e^{(\ell)}={E\over L_e}\mathbf b_e\mathbf u_e^{(\ell)}.\]

This formulation treats both tension and compression via the sign
of axial stress and enforces *all* load cases.

## Constraints

For each load case \(\ell\), normalized constraints are:

\[
\begin{aligned}
g_{u,\ell}&=\max_j|u_j^{(\ell)}|/u_{\rm all}-1,\\
g_{t,\ell}&=\max_e(\sigma_e^{(\ell)}/\sigma_{t,e}^{\rm all})-1,\\
g_{c,\ell}&=\max_e(-\sigma_e^{(\ell)}/\sigma_{c,e}^{\rm all})-1.
\end{aligned}
\]

For the 200-bar case the displacement constraint is absent. Negative values
of a normalized constraint indicate satisfaction. Each load case is solved
separately; simultaneous loads do not replace the individual load cases.

## Fitness (legacy-code compatibility)

The optimization uses

\[C=\sum_{k}\max(0,g_k),\qquad f(\mathbf A)=W(\mathbf A)(1+C)^2.\]

This quadratic static penalty is now documented in the revised manuscript as Eq. (3), with the explicit parameter `epsilon = 2`. The violation sum is over per-load-case and per-constraint-category positive maxima.
The code additionally records the minimum **feasible structural weight**.

## Discrete section projection

For a discrete benchmark with permitted area list
\(\mathcal A\), each proposed continuous component is mapped to

\[\widehat A_i=\arg\min_{a\in\mathcal A}|A_i-a|.\]

The corresponding grouped member areas \(\widehat A_{g(e)}\) are used in
**all** FE stiffness evaluations, structural weights, constraints, and
fitness values. No post-hoc rounding is performed on reported answers.

The exact nearest-neighbor choice for a tie is the first entry in the
sorted allowed-area list. Both 200- and 72-bar designs use this rule.

## TFWO update

The revised TFWO controller retains a population partitioned into
whirlpools (leaders) and objects (particles). Object movement is generated
from nearest and farthest alternate whirlpool leaders, using cosine/sine
angular perturbations. A low-probability single-coordinate reinitialization
is preserved. Leaders also update via pairwise whirlpool interactions and
can be replaced by better particles. Legacy indexing and dimension errors
have been corrected. Section 4 of the accepted article describes the update equations. See the [verification record](VERIFICATION.md) for the checks on the archived results.
