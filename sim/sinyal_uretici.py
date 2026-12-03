import numpy as np

# Temel örnekleme ve pencere parametreleri (50 Hz şebeke, 20 ms = 64 örnek)
FS = 3200.0          # Hz
F0 = 50.0            # Hz
N_SAMPLES = 64       # 1 periyot (20 ms)
T = np.arange(N_SAMPLES) / FS


def uret_inrush(alpha_deg=0.0, lambda_0=0.4, snr_db=35.0, baslangic_ornek=0):
    """Klasik silisli sac çekirdekli tek fazlı trafo için doymalı demeraj (inrush) akımı."""
    w = 2 * np.pi * F0
    alpha = np.deg2rad(alpha_deg)
    t_local = np.maximum(0.0, T - baslangic_ornek / FS)

    # Akı değişimi ve çekirdek doyma eşiği (lambda_sat = 1.05 pu)
    flux = lambda_0 + (np.cos(alpha) - np.cos(w * t_local + alpha))
    flux[T < baslangic_ornek / FS] = lambda_0

    lambda_sat = 1.05
    i_inrush = np.where(flux > lambda_sat, 18.0 * (flux - lambda_sat) ** 1.35, 0.15 * flux)
    i_inrush[T < baslangic_ornek / FS] = 0.0

    # Ölçüm gürültüsü ekleme
    if np.max(np.abs(i_inrush)) > 0:
        sig_power = np.mean(i_inrush ** 2)
        noise_std = np.sqrt(sig_power / (10 ** (snr_db / 10)))
        i_inrush = i_inrush + np.random.normal(0, noise_std, size=N_SAMPLES)

    return i_inrush


def uret_ariza(alpha_deg=30.0, ariza_direnci=1.5, snr_db=35.0, baslangic_ornek=0):
    """Sönümlenen üstel DC bileşenli iç kısa devre arıza akımı."""
    w = 2 * np.pi * F0
    alpha = np.deg2rad(alpha_deg)
    t_local = np.maximum(0.0, T - baslangic_ornek / FS)

    l_kacak = 0.015  # H
    r_toplam = 0.5 + ariza_direnci
    tau = l_kacak / r_toplam
    z = np.sqrt(r_toplam ** 2 + (w * l_kacak) ** 2)
    theta = np.arctan2(w * l_kacak, r_toplam)

    i_peak = 311.0 / z
    i_fault = i_peak * (np.sin(w * t_local + alpha - theta) - np.sin(alpha - theta) * np.exp(-t_local / tau))
    i_fault[T < baslangic_ornek / FS] = 0.0

    sig_power = np.mean(i_fault ** 2)
    noise_std = np.sqrt(sig_power / (10 ** (snr_db / 10)))
    i_fault = i_fault + np.random.normal(0, noise_std, size=N_SAMPLES)

    return i_fault


def harmonik_oran_hesapla(sinyal):
    """DC bileşen temizleme ve 64 noktalı FFT ile I2/I1 oranını hesaplar."""
    sinyal_ac = sinyal - np.mean(sinyal)
    spektrum = np.abs(np.fft.rfft(sinyal_ac))
    i1 = spektrum[1] + 1e-9  # 50 Hz bin
    i2 = spektrum[2]         # 100 Hz bin
    return (i2 / i1) * 100.0


if __name__ == "__main__":
    np.random.seed(42)
    ornek_inrush = uret_inrush(alpha_deg=5.0, lambda_0=0.45)
    ornek_ariza = uret_ariza(alpha_deg=45.0, ariza_direnci=1.0)

    print(f"Örnek Inrush I2/I1 Oranı : %{harmonik_oran_hesapla(ornek_inrush):.2f}")
    print(f"Örnek Arıza  I2/I1 Oranı : %{harmonik_oran_hesapla(ornek_ariza):.2f}")
