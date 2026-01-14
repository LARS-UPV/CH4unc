# CH4unc
Methodologies to estimate sensitivity and correction factors for methane flux rate uncertainty sources

This a first release associated to the manuscript [*Considering the observation and illumination angular configuration for an improved detection and quantification of methane emissions*](https://doi.org/10.5194/egusphere-2025-4924)

## LES sensitivity
This package can read a set of LES simulations and process them to obtain enhancement images considering the angular (illumination and observation) configuration.
Furthermore, it can read multiple simulation files at different angular configuration to calibrate a value of effective wind speed *U*<sub>eff</sub> and Probability of Detection (PoD).

You will first need to configure the processing of *U*<sub>eff</sub> setting the script *ueff_config.py*.
Set noise, pixel resolution and flux rate of the enhancement image

`noise = 50  # noise in ppb.`

`pix_res = (20, 20)  # meters of pixel spatial resolution in x.y`

`q0 = 100  # reference value at which simulations are scaled.`

`sc_factor = 30  # multiplied to q0 will define the simulated flux rates`

Then, you must specify the path to the simulations that are publicly available in Zenodo [(download here)](https://doi.org/10.5281/zenodo.18161182).

`lutbase = HERE_YOUR FILE LOCATION OF SIMULATIONS FROM ZENODO https://doi.org/10.5281/zenodo.18161182`

Now you can run the full process by typing in a python console:

`from LES_sensitivity import run_ueff_calculation`

It will produce a set of results a zip file (*results/LES_sensitivity/ueff_polar_results.npz*) and several plots.
The processing can take over a day if no further parallelisation is used.
We recommend using a higher value of *nproc* in *run_ueff_calculation.py* if a powerful computer is available with a large number of processing cores.

`results = ueff_calculation_efficient.ueff_polar(nproc=8)`

The code is modified to obtain final results of *U*<sub>eff</sub> and PoD but expert users can modify the code to adapt to their need.
For example, the function `process_angle_batch(angle_batch)` in `ueff_calculation_efficient.py` manages the class `les = LESProcessingConversion()` with all intermediate results.
