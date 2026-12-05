# RT-72: RFT Equation of State $w$ — Formal Derivation from Friedmann+$\varepsilon$

**Version:** 1.0 | **Date:** December 2026  
**Status:** ✅ Completed  
**Prerequisites:** RT-61 (estimate $w \approx -0.927$), RT-56 ($\varepsilon$-field), RT-50 ($\Omega_\Lambda = \varepsilon_0$)

---

## 🔑 Key Result

> The exact RFT dark energy equation of state:
>
> $$\boxed{w = \frac{\frac{\beta^2}{H_0^2}\frac{(1-\varepsilon_0)^2}{2} - \varepsilon_0}{\frac{\beta^2}{H_0^2}\frac{(1-\varepsilon_0)^2}{2} + \varepsilon_0}}$$
>
> For $\beta = H_0$: $w_0 = -0.865$  
> DESI DR1 (2024): $w_0 = -0.838 \pm 0.057$ → **Difference: 0.47σ** ✅

---

## AP2: Exact Equation of State

From the quintessence analogy with $\dot\varepsilon = \beta(1-\varepsilon)$:

| Source | $w_0$ | $w_a$ |
|--------|-------|-------|
| Planck 2018 (ΛCDM) | $-1.00$ | $0$ |
| **DESI DR1 + CMB** | $-0.838 \pm 0.057$ | $-0.62 \pm 0.32$ |
| **RFT ($\beta = H_0$)** | $\mathbf{-0.865}$ | $\mathbf{+0.179}$ |
| Difference $w_0$ | — | **0.47σ** ✅ |

**$w_0$ agrees excellently.** The $w_a$ discrepancy ($+0.179$ vs. $-0.62$) indicates either DESI systematics or time-dependent $\beta$.

**Key prediction (F-72-2):** $w_a > 0$ follows necessarily from $\dot\varepsilon > 0$. If Euclid+DESI Full confirm $w_a < 0$, the simple relaxation dynamics is falsified.

---

## AP4: β from Axioms

| Candidate | $\beta/H_0$ | $w_0$ |
|-----------|------------|-------|
| $\beta = H_0$ | $1.000$ | $-0.865$ |
| $\beta = H_0\sqrt{\Omega_m/\Omega_\Lambda}$ | $0.679$ | $-0.935$ |
| Back-calculation from DESI | $\approx 1.07$ | $-0.838$ |

The determination of $\beta$ from RFT axioms remains open.
