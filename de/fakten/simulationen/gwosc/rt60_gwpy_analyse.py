#!/usr/bin/env python3
"""
RT-60: LIGO O3 Stochastisches Hintergrundspektrum via gwpy (kein Login nötig)

Berechnet das normierte Kreuzkorrelations-Spektrum Γ(f) aus öffentlichen
GWOSC-Daten, äquivalent zu C_O3_HL.dat (LIGO DCC G2001287).

Verwendung:
    pip install gwpy numpy scipy matplotlib requests
    python rt60_gwpy_analyse.py --nseg 50 --outdir rt60_output

Parameter:
    --nseg   Anzahl der 32s-Segmente (mehr = besser, aber länger)
             50 Segmente ≈ ~15 Minuten Download + Berechnung
             200 Segmente ≈ ~1 Stunde (empfohlen für gutes Ergebnis)
"""

import argparse, os, sys, time, json
import numpy as np

def get_o3_segments(min_duration=4096, limit=500):
    """Holt Zeiten wo H1 und L1 gleichzeitig in Betrieb waren (O3b, Nov 2019 – Mar 2020)."""
    import requests
    
    # O3b Zeitraum: GPS 1256655618 bis 1269363618
    o3b_start = 1256655618
    o3b_end   = 1269363618
    
    print(f"Hole Segmentliste von GWOSC API...")
    url = (f"https://gwosc.org/timeline/segments/json/O3b_16KHZ_R1/H1_L1/"
           f"{o3b_start}/{o3b_end}/")
    try:
        r = requests.get(url, timeout=30)
        data = r.json()
        segs = data.get('segments', [])
        # Filter: Mindestlänge 4096s (damit wir einen 32s-Block nehmen können)
        good = [(s[0], s[1]) for s in segs if s[1]-s[0] >= min_duration]
        print(f"  Gefunden: {len(good)} nutzbare Segmente in O3b")
        return good[:limit]
    except Exception as e:
        print(f"  GWOSC API nicht erreichbar: {e}")
        # Fallback: bekannte gute Zeiten aus O3b
        fallback = [
            (1256686818, 1256690918),
            (1257000000, 1257010000),
            (1258000000, 1258010000),
            (1259000000, 1259010000),
            (1260000000, 1260010000),
            (1261000000, 1261010000),
            (1262000000, 1262010000),
            (1263000000, 1263010000),
            (1264000000, 1264010000),
            (1265000000, 1265010000),
        ]
        print(f"  Nutze {len(fallback)} Fallback-Zeiten")
        return fallback

def fetch_segment(t0, duration=32, sample_rate=4096):
    """Lädt ein 32s-Segment für H1 und L1 von GWOSC."""
    try:
        from gwpy.timeseries import TimeSeries
    except ImportError:
        print("Bitte installieren: pip install gwpy")
        sys.exit(1)
    
    tend = t0 + duration
    try:
        h1 = TimeSeries.fetch_open_data('H1', t0, tend,
                                         sample_rate=sample_rate, verbose=False)
        l1 = TimeSeries.fetch_open_data('L1', t0, tend,
                                         sample_rate=sample_rate, verbose=False)
        return np.array(h1.value), np.array(l1.value)
    except Exception:
        return None, None

def compute_cc_spectrum(h1, l1, dt, nperseg=4096):
    """Normiertes Kreuzkorrelations-Spektrum."""
    from scipy.signal import csd, welch
    fs = 1.0/dt
    f, Sxy = csd(h1, l1, fs=fs, nperseg=nperseg, window='hann')
    _, Sxx = welch(h1, fs=fs, nperseg=nperseg, window='hann')
    _, Syy = welch(l1, fs=fs, nperseg=nperseg, window='hann')
    C     = np.real(Sxy) / np.where(np.sqrt(Sxx*Syy)>0, np.sqrt(Sxx*Syy), np.nan)
    sigma = np.where(Sxx*Syy>0, 1.0/np.sqrt(Sxx*Syy), 0)
    sigma = sigma / np.nanmax(sigma) if np.nanmax(sigma) > 0 else sigma
    return f, C, sigma

def rft_prediction(f, d_HL_m=3002e3):
    c = 299792458.0
    f0 = c / (2*d_HL_m)
    return np.cos(np.pi*f/(2*f0))**2, f0

def plot_results(f, C_avg, gamma_rft, f0, n_segs, outdir):
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from scipy.ndimage import uniform_filter1d
    except ImportError:
        return None
    
    os.makedirs(outdir, exist_ok=True)
    fig, axes = plt.subplots(2, 1, figsize=(11, 9))
    mask = (f >= 10) & (f <= 500)
    
    C_norm = np.abs(C_avg)
    C_norm = C_norm / np.nanpercentile(C_norm[mask], 99)
    C_smooth = uniform_filter1d(C_norm, size=30)
    
    ax1 = axes[0]
    ax1.plot(f[mask], C_norm[mask], 'b-', alpha=0.4, lw=0.7,
             label=f'|C(f)| normiert [O3b, {n_segs} Segmente]')
    ax1.plot(f[mask], C_smooth[mask], 'g-', lw=2.0, label='Geglättet (30-Pkt)')
    ax1.plot(f[mask], gamma_rft[mask], 'r-', lw=2.5,
             label=f'Γ_RFT(f) = cos²(πf/2f₀)')
    ax1.axvline(f0, color='orange', ls=':', lw=1.5, label=f'f₀ = {f0:.1f} Hz')
    ax1.set_xlabel('Frequenz f [Hz]')
    ax1.set_ylabel('Γ(f) [normiert]')
    ax1.set_title(f'RT-60: RFT Γ(f)-Analyse — LIGO O3b ({n_segs} Segmente, gwpy)')
    ax1.legend(fontsize=9)
    ax1.set_xlim(10, 500); ax1.set_ylim(-0.1, 1.3)
    ax1.grid(True, alpha=0.3)
    
    ax2 = axes[1]
    ax2.plot(f[mask], C_avg[mask], 'b-', alpha=0.5, lw=0.7, label='Re[C(f)]')
    ax2.axhline(0, color='gray', lw=0.8)
    ax2.axvline(f0, color='orange', ls=':', lw=1.5)
    ax2.set_xlabel('Frequenz f [Hz]')
    ax2.set_ylabel('Re[C(f)] (Vorzeichen)')
    ax2.set_title('Vorzeichen-Struktur')
    ax2.set_xlim(10, 500)
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=9)
    
    plt.tight_layout()
    out = os.path.join(outdir, 'rt60_gamma_o3b.png')
    plt.savefig(out, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Plot: {out}")
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--nseg',   type=int, default=50,
                        help='Anzahl Segmente (mehr = besser, Standard: 50)')
    parser.add_argument('--outdir', default='rt60_output')
    parser.add_argument('--dt',     type=float, default=1.0/4096,
                        help='Zeitschritt (Standard: 1/4096 s)')
    args = parser.parse_args()
    
    print("=" * 60)
    print(f"RT-60: LIGO O3b Γ(f)-Analyse ({args.nseg} Segmente, gwpy)")
    print("=" * 60)
    
    segments = get_o3_segments()
    
    # Segmente gleichmäßig aus O3b verteilen
    import random
    random.seed(42)
    times = []
    for (t_start, t_end) in segments:
        # Mehrere Zeitpunkte pro Segment, verteilt
        for _ in range(max(1, (t_end-t_start)//512)):
            t0 = random.randint(t_start+16, t_end-48)
            times.append(t0)
    
    random.shuffle(times)
    times = times[:args.nseg]
    
    print(f"\nAnalysiere {len(times)} Segmente à 32s...")
    
    C_stack = None
    n_good  = 0
    fs_ref  = 1.0/args.dt
    
    for i, t0 in enumerate(times):
        sys.stdout.write(f"\r  Segment {i+1}/{len(times)} (GPS {t0})  ")
        sys.stdout.flush()
        
        h1, l1 = fetch_segment(t0, duration=32, sample_rate=int(fs_ref))
        if h1 is None or len(h1) < 32*int(fs_ref)*0.9:
            continue
        
        f, C, sigma = compute_cc_spectrum(h1, l1, args.dt)
        
        if C_stack is None:
            C_stack = np.zeros_like(C)
        
        # Gewichtetes Mitteln (σ-Gewichtung)
        w = sigma / (np.nansum(sigma) + 1e-30)
        C_stack += C * w
        n_good  += 1
    
    print(f"\n\nErfolgreich: {n_good}/{len(times)} Segmente")
    
    if n_good == 0:
        print("FEHLER: Keine Segmente erfolgreich geladen.")
        sys.exit(1)
    
    C_avg = C_stack / n_good
    gamma_rft, f0 = rft_prediction(f)
    
    # ε-Analyse
    mask_band = (f >= 20) & (f <= 200)
    C_norm = np.abs(C_avg) / np.nanpercentile(np.abs(C_avg[mask_band]), 99)
    eps_mean = np.nanmean(C_norm[mask_band])
    eps_std  = np.nanstd(C_norm[mask_band])
    eps0 = 0.6847
    delta_sigma = abs(eps_mean-eps0)/eps_std if eps_std > 0 else np.nan
    
    # Erste Nullstelle
    sign_changes = np.where(np.diff(np.sign(C_avg[mask_band])))[0]
    f_band = f[mask_band]
    f_null_obs = f_band[sign_changes[0]] if len(sign_changes) > 0 else np.nan
    
    print(f"\n--- ERGEBNISSE ---")
    print(f"Segmente:         {n_good} × 32s = {n_good*32/3600:.2f} h effektive Daten")
    print(f"f₀ geometrisch    = {f0:.2f} Hz")
    print(f"f₀ beobachtet     = {f_null_obs:.2f} Hz" if not np.isnan(f_null_obs) else "f₀ beob. = nicht gefunden")
    print(f"ε_mean (20-200Hz) = {eps_mean:.4f} ± {eps_std:.4f}")
    print(f"ε₀ = Ω_Λ          = {eps0}")
    print(f"Abweichung        = {delta_sigma:.2f}σ")
    
    os.makedirs(args.outdir, exist_ok=True)
    
    # CC-Spektrum speichern (wie C_O3_HL.dat Format)
    dat_file = os.path.join(args.outdir, 'C_O3b_HL_gwpy.dat')
    with open(dat_file, 'w') as fp:
        fp.write(f"# RT-60: Γ(f) aus {n_good} gwpy-Segmenten (O3b, H1×L1)\n")
        fp.write("# freq[Hz]  C(f)  sigma_norm\n")
        for fi, ci in zip(f, C_avg):
            if np.isfinite(ci):
                fp.write(f"{fi:.6f}  {ci:.6e}  1.0\n")
    print(f"Spektrum: {dat_file}  ({os.path.getsize(dat_file)//1024} KB)")
    
    # Ergebnis
    result_file = os.path.join(args.outdir, 'rt60_ergebnis.txt')
    with open(result_file, 'w', encoding='utf-8') as fp:
        fp.write("RT-60: LIGO O3b Γ(f)-Analyse via gwpy\n")
        fp.write("=" * 50 + "\n")
        fp.write(f"Segmente:        {n_good} × 32s = {n_good*32/3600:.2f} h\n")
        fp.write(f"f₀ geometrisch   = {f0:.2f} Hz\n")
        fp.write(f"f₀ beobachtet    = {f_null_obs:.2f} Hz\n")
        fp.write(f"ε_mean 20-200Hz  = {eps_mean:.4f} ± {eps_std:.4f}\n")
        fp.write(f"ε₀ (Ω_Λ)         = {eps0}\n")
        fp.write(f"Abweichung       = {delta_sigma:.2f}σ\n")
    
    plot_results(f, C_avg, gamma_rft, f0, n_good, args.outdir)
    print(f"Ergebnis: {result_file}")
    print("=" * 60)

if __name__ == '__main__':
    main()
