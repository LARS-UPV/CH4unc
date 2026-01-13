import os
import numpy as np

from LES_sensitivity import ueff_calculation_efficient, plot_results

results = ueff_calculation_efficient.ueff_polar(nproc=30)
os.makedirs("results/LES_sensitivity", exist_ok=True)

np.savez(
    "results/LES_sensitivity/ueff_polar_results.npz",
    slope=results["slope"],
    intercept=results["intercept"],
    pod=results["pod"],
    samp3down=results["samp3down"],
    samp3up=results["samp3up"],
    szalist=results["szalist"],
    saalist=results["saalist"],
)

results = np.load("results/LES_sensitivity/ueff_polar_results.npz")

plot_results.plot_ueff_polar(
    results["slope"],
    results["intercept"],
    results["pod"],
    results["samp3down"],
    results["samp3up"],
    results["szalist"],
    results["saalist"]
)

