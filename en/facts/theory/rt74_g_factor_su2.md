# RT-74: $g$-Factor from $SU(2)$ Time Structure

**Version:** 1.0 | **Date:** December 2026  
**Status:** ✅ Completed  
**Prerequisites:** RT-59 (spin = second time dimension), RT-49 (Dirac equation), RT-64 ($4\pi$ spinorial cycle)

---

## 🔑 Key Result

> The complex time coordinate $z_t = e^{i\Delta\varphi/2}$ has a **$4\pi$ period** — the spinor property. The $g$-factor is the ratio of this period to the orbital $2\pi$ period:
>
> $$\boxed{g = \frac{4\pi}{2\pi} = 2 \quad \text{(exact, tree-level)}}$$

---

## The Period Argument

| | First time dimension | Second time dimension (spin) |
|--|---------------------|------------------------------|
| Coordinate | $e^{i\Delta\varphi}$ | $e^{i\Delta\varphi/2}$ |
| Group | $U(1)$ | $SU(2)$ |
| Period | $2\pi$ | $4\pi$ |
| After $2\pi$ rotation | $+1$ (unchanged) | $-1$ (sign flip!) |
| $g$-factor | $1$ | $\mathbf{2}$ |

The same $4\pi$ structure identified in RT-64 (cosmic spinorial cycle $i \to 1 \to -i \to -1 \to i$) produces the electron's $g$-factor.

## QED Corrections (outside RT-74)

$a_e = (g-2)/2 = \alpha/2\pi - 0.328(\alpha/\pi)^2 + \ldots = 0.001159652232$  
Measured: $0.001159652181$ — difference: $5.1 \times 10^{-11}$ ✅ (standard QED)

RT-74 provides $g=2$ (tree-level). Full QED corrections require loop calculations (future RT-78).

## Connection Table

| Result | Source | Status |
|--------|--------|--------|
| $g = 2$ exact | $4\pi/2\pi$ from RT-59 | ✅ Derived |
| Spinor property | $z_t(\Delta\varphi+2\pi) = -z_t$ | ✅ Structural |
| Cosmic $4\pi$ cycle = spinor | RT-64 + RT-74 | ✅ Connected |
| QED correction $\alpha/2\pi$ | Quantum loops | ❌ Open (RT-78) |
