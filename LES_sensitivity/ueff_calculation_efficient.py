#!/usr/bin/env python
# coding: utf-8

import numpy as np
import multiprocessing as mp
from scipy import ndimage
from skimage import measure
from sklearn.linear_model import HuberRegressor

from LES_sensitivity.LES_processing_conversion_efficient import (
    LESProcessingConversion
)
from LES_sensitivity import ueff_config, plot_results, utils


# ---------------------------------------------------------------------
# Worker: process a batch of angles
# ---------------------------------------------------------------------

def process_angle_batch(angle_batch):
    """
    Process a batch of (SZA, SAA) angles.
    For each angle, loop over ALL LES simulations and their snapshots.
    """

    results = []

    for sza, saa in angle_batch:

        u10list = []
        uefflist = []

        # -------------------------------------------------------------
        # Loop over ALL simulations
        # -------------------------------------------------------------
        for sim_idx, lutpath in enumerate(ueff_config.lutpathlist):

            les = LESProcessingConversion()
            les.file_names = lutpath
            les.pixel_res = ueff_config.pix_res[0]
            les.h_res = ueff_config.hres
            les.Q = ueff_config.q

            plumeind = (
                4 if all("multisource" in f for f in lutpath) else 1
            )

            # Load LES ONCE for this simulation
            les.load_les_state(plumeind)

            # Geometry
            les.sza = sza
            les.saa = saa
            les.vza = 0
            les.vaa = 0

            # Project XCH4 ONCE per simulation & angle
            les.project_XCH4()
            xch4_all = les.XCH4
            u10 = les.u10

            noise = np.random.normal(
                0, ueff_config.noise, size=xch4_all[0].shape
            )

            # ---------------------------------------------------------
            # Loop over snapshots for THIS simulation
            # ---------------------------------------------------------
            for snapshot in ueff_config.snapshotindiceslist[sim_idx]:

                xch4 = xch4_all[snapshot] * 1e9 + noise  # converts mol/mol → ppm
                xch4f = ndimage.median_filter(xch4, size=3)

                plume = xch4f > 2 * ueff_config.noise
                labels = measure.label(plume, connectivity=2)

                for r in measure.regionprops(labels):
                    if r.area < 10:
                        labels[labels == r.label] = 0

                plume = labels > 0
                if not plume.any():
                    continue

                ime = (
                    8000
                    * np.sum(xch4[plume]/1000)
                    * ueff_config.pix_res[0]
                    * ueff_config.pix_res[1]
                    * 1000
                    * 0.01604
                    / (1e6 * 22.4)
                )

                l = np.sqrt(
                    plume.sum()
                    * ueff_config.pix_res[0]
                    * ueff_config.pix_res[1]
                )

                if plume.any():
                    # l, start = utils.plume_arc_length_right(plume, pixel_size=ueff_config.pix_res[0])
                    # print(l)
                    ueff = (ueff_config.q * l) / (ime * 3600)
                    u10list.append(
                        np.mean(u10[snapshot - 20:snapshot])
                    )
                    uefflist.append(ueff)

        # -------------------------------------------------------------
        # POD calculation
        # -------------------------------------------------------------
        n_samples = sum(len(r) for r in ueff_config.snapshotindiceslist)
        pod = len(uefflist) / n_samples
        # we split the PoD as those above 3m/s and below 3m/s
        samp_down3ms = np.array(uefflist)[np.array(u10list) < 3].size
        samp_up3ms = np.array(uefflist)[np.array(u10list) > 3].size


        # -------------------------------------------------------------
        # Regression for this (SZA, SAA)
        # -------------------------------------------------------------
        if len(uefflist) >= 2:
            reg = HuberRegressor().fit(
                np.array(u10list).reshape(-1, 1),
                np.array(uefflist),
            )

            if (saa == 0 and sza == 0) or (saa == 90 and sza == 60):
                plot_results.plot_ueff_fitting(
                    u10list,
                    uefflist,
                    ueff_config.q,
                    reg,
                    sza,
                    saa,
                    0,
                    0,
                )

            results.append(
                (sza, saa, reg.coef_[0], reg.intercept_, pod, samp_down3ms, samp_up3ms)
            )
        else:
            results.append((sza, saa, np.nan, np.nan, np.nan, np.nan, np.nan))

    return results


# ---------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------

def ueff_polar(nproc=8):
    szalist = list(range(0, 61, 5))
    saalist = list(range(0, 361, 5))
    angles = [(sza, saa) for sza in szalist for saa in saalist]

    chunks = np.array_split(angles, nproc)

    ctx = mp.get_context("spawn")
    with ctx.Pool(nproc) as pool:
        out = pool.map(
            process_angle_batch,
            [list(c) for c in chunks],
        )

    flat = [r for batch in out for r in batch]

    slope = np.full((len(szalist), len(saalist)), np.nan)
    intercept = np.full_like(slope, np.nan)
    pod = np.zeros_like(slope)
    samp3down = np.zeros_like(slope)
    samp3up = np.zeros_like(slope)

    for (sza, saa, sl, ic, pod_i, samp3downi, samp3upi) in flat:
        i = szalist.index(sza)
        j = saalist.index(saa)

        slope[i, j] = sl
        intercept[i, j] = ic
        pod[i, j] = pod_i
        samp3down[i, j] = samp3downi
        samp3up[i, j] = samp3upi

    return {
        "slope": slope,
        "intercept": intercept,
        "pod": pod,
        "samp3down": samp3down,
        "samp3up": samp3up,
        "szalist": np.array(szalist),
        "saalist": np.array(saalist),
    }
