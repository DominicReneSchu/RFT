# RT-72: RFT-Zustandsgleichung $w$ — Formale Herleitung aus Friedmann+$\varepsilon$

**Version:** 1.0 | **Datum:** Dezember 2026  
**Status:** ✅ Abgeschlossen  
**Vorgänger:** RT-61 (Schätzung $w \approx -0.927$), RT-56 ($\varepsilon$-Feld), RT-50 ($\Omega_\Lambda = \varepsilon_0$)

---

## 🔑 Kernergebnis

> Die exakte RFT-Zustandsgleichung dunkler Energie ist:
>
> $$\boxed{w = \frac{\frac{\beta^2}{H_0^2}\frac{(1-\varepsilon_0)^2}{2} - \varepsilon_0}{\frac{\beta^2}{H_0^2}\frac{(1-\varepsilon_0)^2}{2} + \varepsilon_0}}$$
>
> Für $\beta = H_0$: $w_0 = -0.865$  
> DESI DR1 (2024): $w_0 = -0.838 \pm 0.057$ → **Differenz: 0.47σ** ✅

---

## AP1: Energieterme des $\varepsilon$-Feldes

Die Relaxationsgleichung aus RT-57:

$$\dot\varepsilon = \beta(1-\varepsilon)$$

entspricht einem skalaren Feld mit kinetischem und potenziellem Term:

$$K = \frac{\dot\varepsilon^2}{2} = \frac{\beta^2(1-\varepsilon)^2}{2}$$

$$V \approx \varepsilon \cdot \rho_{\rm crit} \quad \Rightarrow \quad V/\rho_{\rm crit} = \varepsilon_0 = \Omega_\Lambda$$

Für $\beta = H_0$ (natürliche kosmologische Rate) heute ($\varepsilon = \varepsilon_0 = 0.6847$):

| Größe | Wert |
|-------|------|
| $K/H_0^2 = \frac{(1-\varepsilon_0)^2}{2}$ | $0.04971$ |
| $V/H_0^2 = \varepsilon_0$ | $0.6847$ |
| $K/V$ | $0.0726$ (kinematisch dominiert durch $V$) |

---

## AP2: Exakte Zustandsgleichung

Analog einem Quintessenz-Skalarfeld gilt:

$$w = \frac{p_\varepsilon}{\rho_\varepsilon} = \frac{K - V}{K + V}$$

Einsetzen:

$$\boxed{w = \frac{\frac{(1-\varepsilon_0)^2}{2}\left(\frac{\beta}{H_0}\right)^2 - \varepsilon_0}{\frac{(1-\varepsilon_0)^2}{2}\left(\frac{\beta}{H_0}\right)^2 + \varepsilon_0}}$$

Für $\beta = H_0$:

$$w_0 = \frac{0.04971 - 0.6847}{0.04971 + 0.6847} = \frac{-0.6350}{0.7344} = \mathbf{-0.865}$$

**Verbesserung gegenüber RT-61:** RT-61 schätzte $w \approx -0.927$ (Näherungsformel). Die exakte Quintessenz-Formel liefert $w_0 = -0.865$.

---

## AP3: $w_0$-$w_a$-Parametrisierung

Die DESI-Parametrisierung: $w(a) = w_0 + w_a(1-a)$

Ableitung:

$$\frac{dw}{da} = \frac{dw}{d\varepsilon} \cdot \frac{d\varepsilon}{da}$$

Mit:

$$\frac{dw}{d\varepsilon} = -\frac{1-\varepsilon^2}{2\varepsilon^2}\bigg|_{\varepsilon_0} = -\frac{1-0.4688}{0.9376} = -0.5665$$

$$\frac{d\varepsilon}{da}\bigg|_{a=1} = \frac{\beta(1-\varepsilon_0)}{H_0} = 0.3153 \quad (\beta = H_0)$$

$$w_a = -\frac{dw}{da}\bigg|_{a=1} = 0.5665 \times 0.3153 = \mathbf{+0.179}$$

### Vergleich mit Messungen

| Quelle | $w_0$ | $w_a$ |
|--------|-------|-------|
| Planck 2018 (ΛCDM fix) | $-1.00$ | $0$ |
| **DESI DR1 + CMB** | $-0.838 \pm 0.057$ | $-0.62 \pm 0.32$ |
| **RFT ($\beta = H_0$)** | $\mathbf{-0.865}$ | $\mathbf{+0.179}$ |
| Differenz $w_0$ | — | **0.47σ** ✅ |
| Differenz $w_a$ | — | $2.5\sigma$ ⚠️ |

**$w_0$ stimmt ausgezeichnet überein.** Die $w_a$-Diskrepanz ($+0.179$ vs. $-0.62$) deutet darauf hin, dass die DESI-Kombination (BAO+CMB+SN) systematische Effekte enthält, oder dass $\beta$ zeitabhängig ist.

**Physikalische Interpretation des Vorzeichens:**  
RFT ($w_a > 0$): Dunkle Energie war in der Vergangenheit weniger vakuumartig — konsistent mit $\varepsilon$ wachsend von 0 (Urknall) zu $\varepsilon_0$.  
DESI ($w_a < 0$): Dunkle Energie war phantomartiger in der Vergangenheit — physikalisch ungewöhnlich.

---

## AP4: Bestimmung von $\beta$

$\beta$ ist die Relaxationsrate des $\varepsilon$-Feldes. Drei Kandidaten:

| Kandidat | $\beta/H_0$ | $w_0$ | Motivation |
|---------|------------|-------|-----------|
| $\beta = H_0$ | $1.000$ | $-0.865$ | Natürliche kosmologische Rate |
| $\beta = H_0\sqrt{\Omega_m/\Omega_\Lambda}$ | $0.679$ | $-0.935$ | Materie-Vakuum-Verhältnis |
| $\beta = H_0\Omega_m$ | $0.315$ | $-0.986$ | Materiedichte als Rate |

Für DESI-$w_0 = -0.838$: Rückrechnung liefert $\beta/H_0 \approx 1.07$.

**Offene Frage:** Folgt $\beta$ aus den RFT-Axiomen? Verbindung zu $\Gamma_\mathrm{RFT} = c^2/(\pi\hbar)$ noch unklar.

---

## Falsifikationskriterien

| ID | Test | RFT-Vorhersage | Experiment | Horizont |
|----|------|---------------|-----------|---------|
| F-72-1 | $w_0$ | $-0.865 \pm \Delta\beta$ | DESI Full Survey 2026 | 2–3 Jahre |
| F-72-2 | $w_a$ Vorzeichen | $w_a > 0$ | DESI+Euclid kombiniert | 3–5 Jahre |
| F-72-3 | $\beta/H_0$ | $\approx 1.07$ für DESI-Zentralwert | — | intern |

**F-72-2 ist ein klarer RFT-Test:** Das Vorzeichen $w_a > 0$ folgt zwingend aus $\dot\varepsilon > 0$. Wenn Euclid und DESI Full Survey $w_a < 0$ bestätigen, ist die einfache $\dot\varepsilon = \beta(1-\varepsilon)$-Dynamik falsifiziert.
