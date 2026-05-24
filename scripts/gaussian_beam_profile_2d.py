import argparse
import numpy as np
import matplotlib
matplotlib.use('svg')
import matplotlib.pyplot as plt

def compute_intensity(r_mu: float, w0_mu: float, power_w: float) -> np.ndarray:
    w0_cm = w0_mu * 1e-4
    r_cm = r_mu * 1e-4
    
    peak_intensity = (2 * power_w) / (np.pi * w0_cm**2)
    return peak_intensity * np.exp(-2 * (r_cm / w0_cm)**2)
    
def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--w0", type=float, default=1.0, help="Beam spot size radius in micrometers")
    parser.add_argument("--p", type=float, default=1.0, help="Laser power in W")
    args = parser.parse_args()
    
    beam_spot_size_mu = args.w0
    laser_power_p = args.p
    output_filename = f"plots/gaussian_beam_w0_{beam_spot_size_mu}mu_{laser_power_p}W.svg"
    
    r = np.linspace(-3 * beam_spot_size_mu, 3 * beam_spot_size_mu, 500)
    intensity = compute_intensity(r, w0_mu=beam_spot_size_mu, power_w=laser_power_p)
    
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(r, intensity, color='crimson', lw=2,
        label=f'$w_0 = {beam_spot_size_mu}\\ \\mu$m ($D = {2*beam_spot_size_mu}\\ \\mu$m)')
    
    ax.axvline(x=beam_spot_size_mu, color='gray', linestyle='--', alpha=0.7, label='Beam Waist Boundary')
    ax.axvline(x=-beam_spot_size_mu, color='gray', linestyle='--', alpha=0.7)
    
    ax.set_xlabel("Radial Position $r$ ($\\mu$m)")
    ax.set_ylabel("Intensity $I$ ($\\mathrm{W/cm^2}$)")
    ax.grid(True, linestyle=':', alpha=0.5)
    ax.legend(frameon=True)
    
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    print(f"Saved: {output_filename}")
    
if __name__ == "__main__":
    main()