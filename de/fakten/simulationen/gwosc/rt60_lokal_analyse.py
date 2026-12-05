#!/usr/bin/env python3
"""
RT-60: LIGO O3 Stochastisches Γ(f) aus lokalen HDF5-Dateien
Kein gwpy, kein Login — nur h5py + scipy + matplotlib

Teilt die 4096s-Datei in 128 × 32s-Segmente und mittelt das CC-Spektrum.
Das entspricht einer stochastischen Analyse über 68 Minuten Daten.

Verwendung:
  python rt60_lokal_analyse.py \
    --h1 H-H1_LOSC_4_V2-1126257414-4096.hdf5 \
    --l1 L-L1_LOSC_4_V2-1126257414-4096.hdf5 \
    --outdir rt60_output
"""

import argparse, os, sys
import numpy as np

def load_losc(filepath):
    import h5py
    with h5py.File(filepath,'r') as f:
        strain = f['strain/Strain'][:]
        try:
            dt = float(f['strain/Strain'].attrs['Xspacing'])
            t0 = float(f['strain/Strain'].attrs['Xstart'])
        except KeyError:
            dt = 1.0/4096; t0 = 0.0
    return strain, dt, t0

def cc_spectrum_segmented(h1, l1, dt, seg_len_s=32, overlap=0, nperseg=4096):
    """
    Stochastische CC-Spektrum-Schätzung durch Segment-Mittelung.
    Teilt Daten in seg_len_s-Segmente und mittelt Γ(f).
    """
    from scipy.signal import csd, welch

    fs = 1.0/dt
    seg_len = int(seg_len_s * fs)
    n_segs  = len(h1) // seg_len
    step    = int(seg_len * (1 - overlap))

    print(f"  Segmentierung: {n_segs} × {seg_len_s}s = {n_segs*seg_len_s/60:.1f} min")

    C_sum    = None
    w_sum    = None
    n_ok     = 0

    for i in range(n_segs):
        s = i * step
        e = s + seg_len
        if e > len(h1): break

        seg_h = h1[s:e]
        seg_l = l1[s:e]

        # Verwerfe Segmente mit zu großer Amplitude (Glitches)
        if np.std(seg_h) > 1e-18 or np.std(seg_l) > 1e-18:
            continue

        f, Sxy = csd(seg_h, seg_l, fs=fs, nperseg=nperseg, window='hann')
        _, Sxx = welch(seg_h, fs=fs, nperseg=nperseg, window='hann')
        _, Syy = welch(seg_l, fs=fs, nperseg=nperseg, window='hann')

        denom = np.sqrt(Sxx * Syy)
        ok    = denom > 0
        C_i   = np.where(ok, np.real(Sxy)/denom, 0.0)
        w_i   = np.where(ok, 1.0/np.sqrt(Sxx[ok].mean() * Syy[ok].mean()), 0.0) * ok

        if C_sum is None:
            C_sum = np.zeros_like(C_i)
            w_sum = np.zeros_like(w_i, dtype=float)

        C_sum += C_i
        w_sum += ok.astype(float)
        n_ok  += 1

    if n_ok == 0:
        raise RuntimeError("Keine gültigen Segmente!")

    C_avg = C_sum / n_ok
    print(f"  Gültige Segmente: {n_ok}/{n_segs}")
    return f, C_avg, n_ok

def rft_prediction(f, d_HL_m=3002e3):
    c = 299792458.0
    f0 = c/(2*d_HL_m)
    return np.cos(np.pi*f/(2*f0))**2, f0

def plot_results(f, C_avg, gamma_rft, f0, n_segs, outdir):
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from scipy.ndimage import uniform_filter1d
    except ImportError:
        print("matplotlib fehlt"); return None

    os.makedirs(outdir, exist_ok=True)
    fig, axes = plt.subplots(2,1,figsize=(11,9))
    mask = (f >= 10) & (f <= 500)

    # Normierung auf 99-Perzentile im Band
    band = (f >= 20) & (f <= 200)
    p99  = np.nanpercentile(np.abs(C_avg[band]), 99)
    C_norm   = np.abs(C_avg) / (p99 + 1e-30)
    C_smooth = uniform_filter1d(C_norm, size=40)

    ax1 = axes[0]
    ax1.plot(f[mask], C_norm[mask], 'b-', alpha=0.4, lw=0.7,
             label=f'|Γ_obs(f)| ({n_segs} Seg. à 32s = {n_segs*32/60:.0f} min)')
    ax1.plot(f[mask], C_smooth[mask], 'g-', lw=2.0, label='Geglättet (40-Pkt)')
    ax1.plot(f[mask], gamma_rft[mask], 'r-', lw=2.5,
             label='Γ_RFT(f) = cos²(πf/2f₀)')
    ax1.axvline(f0, color='orange', ls=':', lw=1.5, label=f'f₀ = {f0:.1f} Hz')
    ax1.set_xlabel('Frequenz f [Hz]')
    ax1.set_ylabel('Γ(f) [normiert]')
    ax1.set_title(f'RT-60: RFT Γ(f) — LIGO O3 ({n_segs} Segmente, {n_segs*32/60:.0f} min)')
    ax1.legend(fontsize=9); ax1.set_xlim(10,500); ax1.set_ylim(-0.1,1.3)
    ax1.grid(True, alpha=0.3)

    ax2 = axes[1]
    ax2.plot(f[mask], C_avg[mask], 'b-', alpha=0.5, lw=0.7, label='Re[C(f)] Vorzeichen')
    ax2.axhline(0, color='gray', lw=0.8)
    ax2.axvline(f0, color='orange', ls=':', lw=1.5)
    ax2.set_xlabel('Frequenz f [Hz]')
    ax2.set_ylabel('Re[Γ(f)]')
    ax2.set_title('Vorzeichen-Struktur des CC-Spektrums')
    ax2.set_xlim(10,500); ax2.grid(True, alpha=0.3); ax2.legend(fontsize=9)

    plt.tight_layout()
    out = os.path.join(outdir,'rt60_gamma_segmentiert.png')
    plt.savefig(out, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Plot: {out}")
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--h1', required=True)
    parser.add_argument('--l1', required=True)
    parser.add_argument('--outdir', default='rt60_output')
    parser.add_argument('--seg', type=int, default=32,
                        help='Segmentlänge in Sekunden (Standard: 32)')
    args = parser.parse_args()

    print("="*60)
    print("RT-60: Segmentierte Γ(f)-Analyse (kein gwpy nötig)")
    print("="*60)

    print(f"\nLade H1: {args.h1}")
    s_h1, dt, t0 = load_losc(args.h1)
    print(f"  {len(s_h1)} Samples, {1/dt:.0f} Hz, GPS {t0:.0f}")

    print(f"Lade L1: {args.l1}")
    s_l1, dt_l, t0_l = load_losc(args.l1)
    print(f"  {len(s_l1)} Samples, {1/dt_l:.0f} Hz, GPS {t0_l:.0f}")

    n = min(len(s_h1), len(s_l1))

    print(f"\nBerechne segmentiertes CC-Spektrum ({args.seg}s-Segmente)...")
    f, C_avg, n_segs = cc_spectrum_segmented(s_h1[:n], s_l1[:n], dt,
                                              seg_len_s=args.seg)

    gamma_rft, f0 = rft_prediction(f)

    # ε-Analyse
    band = (f >= 20) & (f <= 200)
    p99  = np.nanpercentile(np.abs(C_avg[band]), 99)
    C_norm   = np.abs(C_avg) / (p99 + 1e-30)
    eps_mean = np.nanmean(C_norm[band])
    eps_std  = np.nanstd(C_norm[band])
    eps0 = 0.6847
    dsig = abs(eps_mean-eps0)/eps_std if eps_std > 0 else float('nan')

    # Erste Nullstelle
    band_arr = C_avg[band]
    f_band   = f[band]
    sc = np.where(np.diff(np.sign(band_arr)))[0]
    f_null = f_band[sc[0]] if len(sc) > 0 else float('nan')

    # Vergleich mit vorherigen Ergebnissen
    print(f"\n--- ERGEBNISSE ---")
    print(f"Daten:            {n_segs} Seg. × {args.seg}s = {n_segs*args.seg/60:.1f} min")
    print(f"f₀ geometrisch    = {f0:.2f} Hz  (Vorhersage)")
    print(f"f₀ beobachtet     = {f_null:.2f} Hz  (1. Vorzeichenwechsel)")
    print(f"ε_mean (20-200Hz) = {eps_mean:.4f} ± {eps_std:.4f}")
    print(f"ε₀ = Ω_Λ          = {eps0}")
    print(f"Abweichung        = {dsig:.2f}σ")
    print(f"\nVergleich mit früheren Tests:")
    print(f"  32s GW150914:   3.42σ  (1 Segment)")
    print(f"  4096s (1 Seg.): 1.99σ  (68 min, 1 Segment nperseg=16384)")
    print(f"  Jetzt:          {dsig:.2f}σ  ({n_segs} Segmente à {args.seg}s gemittelt)")

    os.makedirs(args.outdir, exist_ok=True)

    # Spektrum als .dat speichern
    dat = os.path.join(args.outdir,'C_O3_HL_segmentiert.dat')
    with open(dat,'w') as fp:
        fp.write(f"# RT-60: {n_segs} Segmente × {args.seg}s\n")
        fp.write("# freq[Hz]  C(f)\n")
        for fi, ci in zip(f, C_avg):
            if np.isfinite(ci):
                fp.write(f"{fi:.6f}  {ci:.6e}\n")
    print(f"Spektrum: {dat}")

    res = os.path.join(args.outdir,'rt60_ergebnis.txt')
    with open(res,'w',encoding='utf-8') as fp:
        fp.write("RT-60: Segmentierte Γ(f)-Analyse\n"+"="*50+"\n")
        fp.write(f"Daten:   {n_segs} × {args.seg}s = {n_segs*args.seg/60:.1f} min\n")
        fp.write(f"f₀ geo   = {f0:.2f} Hz\n")
        fp.write(f"f₀ obs   = {f_null:.2f} Hz\n")
        fp.write(f"ε_mean   = {eps_mean:.4f} ± {eps_std:.4f}\n")
        fp.write(f"ε₀ (Ω_Λ) = {eps0}\n")
        fp.write(f"Abw.     = {dsig:.2f}σ\n")
        fp.write(f"\nFrüherer Test (68min, 1 nperseg=16384): 1.99σ\n")
        fp.write(f"Dieser Test ({n_segs} Seg. à {args.seg}s gemittelt):  {dsig:.2f}σ\n")

    plot_results(f, C_avg, gamma_rft, f0, n_segs, args.outdir)
    print(f"Ergebnis: {res}")
    print("="*60)

if __name__ == '__main__':
    main()
