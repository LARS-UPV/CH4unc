#!/usr/bin/env python
# coding: utf-8

import numpy as np
import math
import netCDF4 as nc
from scipy.interpolate import RectBivariateSpline

# Constants (unchanged)
M_gas = 16.04246
n_total_air = 3.6055e5
kappa = 0.2854


class LESProcessingConversion:
    """
    Efficient LES → XCH4 conversion.
    Angle-independent LES state is cached.
    Angle-dependent projection uses RectBivariateSpline (unchanged numerics).
    """

    def __init__(self):
        # Geometry
        self.sza = 0
        self.saa = 0
        self.vza = 0
        self.vaa = 0

        # Resolution
        self.pixel_res = 20
        self.h_res = 20

        # Emissions
        self.Q = 3000

        # LES storage
        self.file_names = None
        self.VMR = None
        self.n_tot_air_at_each_level = None
        self.delta_H = None
        self.xgrid = None
        self.ygrid = None
        self.nz = None

        # Diagnostics
        self.XCH4 = None
        self.mass_methane_frame = None
        self.u10 = None

    # ------------------------------------------------------------------
    # One-time LES load (angle-independent)
    # ------------------------------------------------------------------

    def load_les_state(self, plumeind=None):
        datasets = [nc.Dataset(f) for f in self.file_names]

        # --- Tracer ---
        if plumeind is None:
            self.VMR = np.concatenate(
                [ds.variables['plume'][:] for ds in datasets]
            )
        else:
            self.VMR = np.concatenate(
                [ds.variables[f'plume{plumeind}'][:] for ds in datasets]
            )

        # --- Thermodynamics ---
        PB = np.concatenate([ds.variables['PB'][:] for ds in datasets])
        P = np.concatenate([ds.variables['P'][:] for ds in datasets]) + PB

        Tpert = np.concatenate([ds.variables['T'][:] for ds in datasets])
        T = (300 + Tpert) * (P / 100000) ** kappa

        PH = np.concatenate([ds.variables['PH'][:] for ds in datasets])
        PHB = np.concatenate([ds.variables['PHB'][:] for ds in datasets])
        H = (PH + PHB) / 9.80665

        A = self.pixel_res ** 2
        R = 8.314

        self.n_tot_air_at_each_level = P * A / (R * T)
        self.delta_H = np.diff(H, axis=1)

        _, self.nz, ny, nx = self.VMR.shape
        self.xgrid = np.arange(nx) * self.pixel_res
        self.ygrid = np.arange(ny) * self.pixel_res

        # --- Wind ---
        U10 = np.concatenate([ds.variables['U10'][:] for ds in datasets])
        V10 = np.concatenate([ds.variables['V10'][:] for ds in datasets])
        self.u10 = np.sqrt(
            U10[:, 5:-5, 5:-5] ** 2 + V10[:, 5:-5, 5:-5] ** 2
        )

    # ------------------------------------------------------------------
    # Angle-dependent projection (unchanged numerics)
    # ------------------------------------------------------------------

    def get_shift(self, ZA, AA, ind_l):
        shift = ind_l * self.h_res * math.tan(math.radians(ZA))
        return (
            shift * math.cos(math.radians(AA)),
            shift * math.sin(math.radians(AA)),
        )

    def project_XCH4(self):
        t = self.VMR.shape[0]
        A = self.pixel_res ** 2

        n_tot = self.VMR * self.n_tot_air_at_each_level * self.delta_H

        ch4_sun = np.zeros((t, len(self.ygrid), len(self.xgrid)))
        ch4_view = np.zeros_like(ch4_sun)

        for k in range(self.nz):
            xs, ys = self.get_shift(self.sza, self.saa, k)
            xv, yv = self.get_shift(self.vza, self.vaa, k)

            for s in range(t):
                sp = RectBivariateSpline(
                    self.ygrid,
                    self.xgrid,
                    n_tot[s, k]
                )

                ch4_sun[s] += sp(self.ygrid - ys, self.xgrid - xs)
                ch4_view[s] += sp(self.ygrid - yv, self.xgrid - xv)

        amfs = 1 / math.cos(math.radians(self.sza))
        amfv = 1 / math.cos(math.radians(self.vza))

        ch4 = (amfs * ch4_sun + amfv * ch4_view) / (amfs + amfv)
        ch4 = ch4[:, 5:-5, 5:-5]

        self.XCH4 = ch4 / (n_total_air * A)
        self.mass_methane_frame = np.sum(ch4, axis=(1, 2)) * M_gas

        # --------------------------------------------------
        # Scale XCH4 to correct emission rate
        # --------------------------------------------------
        min_span = 2  # minutes

        Q_initial = (
                            self.mass_methane_frame[5] - self.mass_methane_frame[1]
                    ) / (min_span / 60) / 1e3  # kg/h

        scale_factor = self.Q / Q_initial
        self.XCH4 *= scale_factor
