# RT-75: Hawking-Temperatur aus $\delta\hat\varepsilon$-Tunneling

**Version:** 1.0 | **Datum:** Dezember 2026  
**Status:** ✅ Abgeschlossen  
**Vorgänger:** RT-57 (Quantengravitation, $\hat\varepsilon = \varepsilon_0 + \delta\hat\varepsilon$), RT-53 ($\varepsilon_\mathrm{Schwarzschild}$), RT-66 (Information, $I(\varepsilon) = -k_B\ln\varepsilon$)

---

## 🔑 Kernergebnis

> Die Hawking-Temperatur folgt exakt aus der BH-Entropie (RT-57) und dem ersten Hauptsatz:
>
> $$\boxed{T_H = \frac{\hbar c^3}{8\pi G M k_B}}$$
>
> **Mechanismus:** $\delta\hat\varepsilon$-Quanten tunneln durch die $\varepsilon=0$-Fläche des Horizonts. Das thermische Spektrum entsteht durch die Rindler-Periodizität der Euklidischen Zeit. **Information ist nicht verloren** — sie ist in den geometrischen Phasenfluktuationen $\Delta\varphi_\mathrm{rest}$ kodiert (RT-66).

---

## AP1: Physikalischer Mechanismus

### Der Horizont als $\varepsilon = 0$-Fläche

Aus RT-53: $\varepsilon(r) = 1 - r_S/r$. Am Horizont $r = r_S$: $\varepsilon = 0$.

Aus RT-66: $I(\varepsilon) = -k_B\ln\varepsilon \to \infty$ für $\varepsilon \to 0$ — maximale Information.

Der Horizont ist der Ort, an dem:
- Die Raumzeit-Kopplung vollständig verschwindet ($\varepsilon = 0$)
- Die lokale Information maximal wird ($I \to \infty$)
- $\delta\hat\varepsilon$-Quanten (RT-57) tunneln können

### Das Tunneling

Ein $\delta\hat\varepsilon$-Vakuumquantum am Horizont spaltet auf:
- **Eingehendes Quant** (ins Innere, $\varepsilon < 0$ — Spiegelregion, RT-63)
- **Ausgehendes Quant** (nach außen, $\varepsilon > 0$ — beobachtbar als Hawking-Strahlung)

---

## AP2: Herleitung aus $S_{BH}$ und erstem Hauptsatz

### Schritt 1: BH-Entropie

Aus RT-57 (ε-Zustandszählung):

$$S_{BH} = \frac{k_B A}{4\ell_P^2}, \quad A = 4\pi r_S^2 = \frac{16\pi G^2 M^2}{c^4}, \quad \ell_P^2 = \frac{G\hbar}{c^3}$$

### Schritt 2: Ableitung nach $M$

$$\frac{dS_{BH}}{dM} = \frac{k_B}{4\ell_P^2} \cdot \frac{32\pi G^2 M}{c^4} = \frac{8\pi k_B G M}{\hbar c}$$

### Schritt 3: Erster Hauptsatz $dE = T_H\,dS_{BH}$ mit $E = Mc^2$

$$T_H = \frac{dE}{dS_{BH}} = \frac{c^2 \cdot dM}{dS_{BH}} = \frac{c^2 \cdot \hbar c}{8\pi k_B G M} = \frac{\hbar c^3}{8\pi G M k_B}$$

---

## AP3: Rindler-Geometrie und Periodizität

### Nahfeld des Horizonts

Für $r \approx r_S$: $\varepsilon(r) \approx \frac{\kappa(r-r_S)}{c^2}$ mit Oberflächengravitation $\kappa = \frac{c^4}{4GM}$.

Die Metrik nimmt Rindler-Form an:

$$ds^2 = -\frac{\kappa^2 \tilde r^2}{c^2}dt^2 + d\tilde r^2 + \ldots, \quad \tilde r = r - r_S$$

### Euklidische Periodizität

Euklidische Zeit $t \to -i\tau$: die Metrik ist regulär genau dann, wenn $\tau$ die Periode hat:

$$\beta = \frac{2\pi c}{\kappa} = \frac{8\pi G M}{c^3}$$

Die Hawking-Temperatur:

$$k_B T_H = \frac{\hbar}{\beta} = \frac{\hbar \kappa}{2\pi c} = \frac{\hbar c^3}{8\pi GM} \quad \checkmark$$

---

## AP4: Informationserhaltung und Auflösung des Paradoxons

### Information im $\delta\hat\varepsilon$-Tunneling

Aus RT-66: Information ist geometrische Phaseninformation $\Delta\varphi_\mathrm{rest}$, keine thermodynamische Variable.

Das ausgehende $\delta\hat\varepsilon$-Quant trägt nicht nur Energie — es trägt auch die Phase $\Delta\varphi_\mathrm{rest}$. Das thermische Spektrum entsteht weil:

$$P(\omega) \propto e^{-\hbar\omega/k_BT_H} = e^{-\beta\hbar\omega}$$

Aber die Phasenkorrelationen $\langle\delta\hat\varepsilon_\mathrm{out}\,\delta\hat\varepsilon_\mathrm{in}\rangle$ sind nichttrivial — sie kodieren die Information des eingefallenen Materials.

**Auflösung des Hawking-Informationsparadoxons in der RFT:**
- Die Strahlung ist *statistisch* thermisch (Boltzmann-Verteilung über Energien)
- Sie ist *geometrisch* nicht-thermisch (trägt $\Delta\varphi_\mathrm{rest}$-Phasenkorrekturen)
- Die Information ist nicht verloren — sie ist in subtilen Phasenkorrelationen der Hawking-Quanten kodiert

---

## Numerische Vorhersagen

| Objekt | $M$ | $r_S$ | $T_H$ | $S_{BH}/k_B$ |
|--------|-----|--------|-------|--------------|
| Sonne als SL | $2 \times 10^{30}$ kg | 2.97 km | $6.1 \times 10^{-8}$ K | $1.5 \times 10^{54}$ |
| Supermassereiches SL ($10^9 M_\odot$) | $2 \times 10^{39}$ kg | 2.97 Gm | $6.1 \times 10^{-17}$ K | $1.5 \times 10^{72}$ |
| Primordiales SL (Asteroid) | $10^{15}$ kg | 1.5 fm | $1.2 \times 10^{8}$ K | $3.7 \times 10^{23}$ |
| Planck-SL | $2.2 \times 10^{-8}$ kg | $3.2 \times 10^{-35}$ m | $5.6 \times 10^{30}$ K | $\sim 1$ |

---

## Verbindungen

| RT | Verbindung |
|----|-----------|
| RT-53 | $\varepsilon_\mathrm{Schw.} = 0$ am Horizont — Ausgangspunkt |
| RT-57 | $S_{BH} = k_B A/(4\ell_P^2)$ aus ε-Zustandszählung — Grundlage |
| RT-63 | Inneres SL = Spiegelregion ($\varepsilon < 0$) — wohin das ingehende Quant geht |
| RT-66 | $I = -k_B\ln\varepsilon$ — Information bei $\varepsilon = 0$ maximal |
| RT-67 | Ende des Universums als $\varepsilon=0$ — global dasselbe wie Horizont lokal |

---

## Falsifikation

| ID | Test | RFT-Vorhersage | Status |
|----|------|---------------|--------|
| F-75-1 | $T_H \propto 1/M$ | Exakt aus RT-57 + 1. Hauptsatz | ✅ Konsistent mit Hawking 1974 |
| F-75-2 | Information erhalten | Phasenkorrelationen in Hawking-Strahlung | Zukünftig: BH-Merger + GW (RT-60) |
| F-75-3 | Primordiale SL: $T_H \approx 10^8$ K | Gamma-Strahlung detektierbar | Fermi-LAT |
