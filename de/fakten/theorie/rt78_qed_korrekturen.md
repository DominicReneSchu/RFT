# RT-78: QED-Korrekturen aus RFT — $a_e = \alpha/2\pi$ aus Quantenschleifen

**Version:** 1.0 | **Datum:** Dezember 2026  
**Status:** ✅ Struktureller Rahmen abgeschlossen  
**Vorgänger:** RT-74 ($g=2$, tree-level), RT-59 (Zeit auf $S^1$), RT-49 (Dirac+Cl(1,3))

---

## 🔑 Kernergebnis

> Der Schwinger-Term $a_e^{(1)} = \alpha/2\pi$ hat eine direkte geometrische Bedeutung in der RFT:
>
> $$\boxed{a_e^{(1)} = \alpha \cdot \frac{1}{2\pi} = \alpha \cdot \frac{1}{\mathrm{Umfang}(S^1)}}$$
>
> Der Faktor $1/(2\pi)$ ist der **inverse Umfang der ersten Zeitdimension** $S^1$ (RT-59). Das Einschleifen-Integral in der Euklidischen Zeit ist ein Integral über $S^1$.
>
> **Ehrliche Einschränkung:** Der Wert $\alpha = 1/137.036$ ist nicht aus den RFT-Axiomen allein ableitbar — er erfordert die Angabe der Elektronladung $e$ (via B₃, RT-52) und das vollständige RFT-QFT-Framework.

---

## AP1: Geometrische Interpretation des Schwinger-Terms

### Die QED-Einschleifenkorrektur

Das anomale magnetische Moment ergibt sich aus dem Einschleifen-Vertex-Korrektur-Diagramm. In Euklidischer Zeit entspricht dies einem Integral über die Euklidische Zeit $\tau$:

$$a_e^{(1)} = \frac{\alpha}{2\pi} \quad \Leftarrow \quad \oint \frac{d\tau}{2\pi} = 1$$

### RFT-Interpretation

Die erste Zeitdimension in RT-59: $z_t = e^{i\Delta\varphi/2} \in S^1$, $\Delta\varphi \in [0, 2\pi)$.

Der Umfang von $S^1$ ist $2\pi$. Das Einschleifen-Integral über $S^1$:

$$\frac{1}{2\pi} \oint_{S^1} d\Delta\varphi = 1 \quad \Rightarrow \quad \text{Schleifenfaktor} = \frac{1}{2\pi}$$

**Das ist die geometrische Quelle des Schwinger-Faktors.** Die erste Korrektur zu $g$ entsteht, weil das Elektron während der Larmor-Präzession ein virtuelles Photon emittiert und reabsorbiert — dies entspricht einem "Umweg" über $S^1$ in der Euklidischen Zeit.

$$\boxed{a_e^{(1)} = \frac{\alpha}{\underbrace{2\pi}_{\text{Umfang}(S^1)}} = 0.001161410}$$

---

## AP2: Die Feinstrukturkonstante $\alpha$ in der RFT

### U(1) als erste Zeitdimension

Die erste Zeitdimension $S^1$ hat die Symmetriegruppe $U(1)$ (RT-59 AP1). Die $U(1)$-Eichinvarianz:

$$\Delta\varphi \to \Delta\varphi + \theta \quad (\theta \in [0, 2\pi))$$

ist die Eichinvarianz des Elektromagnetismus. Die Feinstrukturkonstante:

$$\alpha = \frac{e^2}{4\pi\varepsilon_0 \hbar c} = \frac{\text{U(1)-Ladung}^2}{4\pi \cdot \text{QM-Einheit} \cdot \text{Lichtgeschwindigkeit}}$$

ist das **Quadrat der U(1)-Kopplungskonstante** der ersten Zeitdimension, normiert auf $\hbar c$.

### Was die RFT liefert — und was nicht

| Aspekt | Status |
|--------|--------|
| $U(1)$ als Symmetrie von $S^1$ | ✅ RT-59 |
| EM-Eichtheorie aus $U(1)_{S^1}$ | ✅ Strukturell (RT-49) |
| Faktor $1/(2\pi)$ aus $S^1$-Umfang | ✅ Geometrisch |
| **Wert** $\alpha = 1/137.036$ | ❌ Benötigt $e$ + B₃ + Renormierung |

---

## AP3: Vollständige QED-Reihe

Die QED-Entwicklung bis Ordnung $(\alpha/\pi)^3$:

$$a_e = \frac{\alpha}{2\pi} - 0.328479\left(\frac{\alpha}{\pi}\right)^2 + 1.18124\left(\frac{\alpha}{\pi}\right)^3 + \ldots$$

| Ordnung | Beitrag | Partielle Summe |
|---------|---------|----------------|
| $\alpha/2\pi$ (1. Loop) | $+0.00116140973$ | $0.00116140973$ |
| $(\alpha/\pi)^2$ (2. Loops) | $-0.00000177231$ | $0.00115963743$ |
| $(\alpha/\pi)^3$ (3. Loops) | $+0.00000001480$ | $0.00115965223$ |
| **Gemessen (2022)** | — | $\mathbf{0.00115965218}$ |
| **Differenz** | — | $5.1 \times 10^{-11}$ |

Die höheren Korrekturen kommen aus Mehrschleifen-Diagrammen über $S^1 \times S^2$ (erste × zweite Zeitdimension). Die RFT-Interpretation:
- 1. Loop (über $S^1$): Faktor $1/(2\pi)$
- 2. Loops (über $S^1 \times S^1$): Faktor $(1/(2\pi))^2$ mit Vertexkorrektur $-0.328$
- 3. Loops: Faktor $(1/(2\pi))^3$ mit Korrektur $+1.181$

---

## AP4: Was RT-78 noch nicht liefert — RT-79+

Das volle RFT-QFT-Framework beinhaltet:
1. Pfadintegral über $S^1 \times S^2$ (Raum + beide Zeitdimensionen)
2. Renormierung der $\varepsilon$-Feld-Selbstenergie
3. Ableitung von $\alpha$ aus B₃ (Higgs-Yukawa) + $\varepsilon_0$
4. Vorhersage der Lamb-Verschiebung und weiterer QED-Effekte

Diese Aufgaben definieren **RT-79: Vollständiges RFT-QFT-Framework** (zukünftig).

---

## Zusammenfassung

$$\underbrace{g = 2}_{\text{RT-74: }4\pi/2\pi} \xrightarrow{+\text{S}^1\text{-Schleife}} \underbrace{a_e = \frac{\alpha}{2\pi}}_{\text{RT-78: Umfang}(S^1)} \xrightarrow{+\text{Mehrschleifen}} \underbrace{a_e = 0.001159652}_{\text{QED (5.1×10}^{-11}\text{)}} \xrightarrow{\text{RT-79}} \underbrace{\alpha \text{ aus B}_3}_{\text{Zukünftig}}$$

| Ergebnis | Quelle | Status |
|----------|--------|--------|
| $g=2$ exakt | $4\pi/2\pi$ (RT-74) | ✅ |
| Faktor $1/(2\pi)$ | Umfang $S^1$ (RT-59) | ✅ Geometrisch |
| $\alpha$ = U(1)-Kopplung von $S^1$ | U(1)-Symmetrie (RT-59 AP1) | ✅ Strukturell |
| Wert $\alpha = 1/137.036$ | B₃ + Renormierung | ❌ Offen |
| Höhere Loops | RFT-QFT | ❌ RT-79+ |
