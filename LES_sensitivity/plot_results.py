import numpy as np
import os

import matplotlib
import matplotlib.pyplot as pt
from matplotlib_scalebar.scalebar import ScaleBar
import random
from matplotlib.colors import Normalize, TwoSlopeNorm
import matplotlib as mpl

from scipy.ndimage import gaussian_filter


def plot_ueff_fitting(u10list, uefflist, q, lm, sza, saa, vza, vaa):
    u10range = np.arange(np.min(u10list), np.max(u10list) + 0.1, 0.1)
    pt.scatter(u10list, uefflist, s=50, facecolors='none', edgecolors='blue')
    pt.plot(u10range, lm.predict(u10range.reshape(-1, 1)), '-', color='orange',
            label='$' + str(round(lm.coef_[0], 2)) + 'U_{10} + ' + str(round(lm.intercept_, 2)) + '$', linewidth=4)
    # pt.plot(u10range, 0.33 * u10range + 0.45, '-', color='black', label='$0.33U_{10} + 0.45$', linewidth=1)
    # pt.plot(u10range, 0.34 * u10range + 0.44, '-', color='black', label='$0.34U_{10} + 0.44$', linewidth=1)
    ax = pt.gca()
    ax.set_ylim((0.5, 5))
    ax.set_xlabel('$\mathregular{U_{10} (10-min-average) [m/s]}$', fontsize=12)
    ax.set_ylabel('$\mathregular{U_{eff} [m/s]}$', fontsize=12)
    pt.legend(loc='upper left', prop={'size': 14})
    pt.tight_layout()
    pt.savefig(os.path.join('results', 'LES_sensitivity',
                            'ueff' + str(int(q)) + 'kgh' + 'sza' + str(sza) + 'saa' + str(saa) + 'vza' + str(
                                vza) + 'vaa' + str(vaa) + '.png'), dpi=300)
    pt.close()


def plot_ueff_fittingmulti(u10list, uefflist, q, coeff_multi, u10_est_multi, uefflist_multi, coeff_multiplume):
    u10range = np.arange(np.min(u10list), np.max(u10list) + 0.1, 0.1)
    pt.plot(u10range, 0.33 * u10range + 0.45, '-', color='black', label='$0.33U_{10} + 0.45$', linewidth=1)
    # pt.plot(u10range, 0.34 * u10range + 0.44, '-', color='black', label='$0.34U_{10} + 0.44$', linewidth=1)
    color = ["#" + ''.join([random.choice('0123456789ABCDEF') for i in range(6)]) for j in range(9)]
    for plume in range(len(coeff_multiplume)):
        pt.plot(u10_est_multi[plume], uefflist_multi[plume], ".", color=color[plume])
        pt.plot(u10range, coeff_multiplume[plume][0] * u10range + coeff_multiplume[plume][1], '-', color=color[plume],
                label='$' + str(round(coeff_multiplume[plume][0], 2)) + 'U_{10} + ' + str(
                    round(coeff_multiplume[plume][1], 2)) + '$ (plume' + str(plume + 1) + ')', linewidth=2)
    pt.plot(u10list, uefflist, ".", color='orange')
    pt.plot(u10range, coeff_multi[0] * u10range + coeff_multi[1], '-', color='orange',
            label='$' + str(round(coeff_multi[0], 2)) + 'U_{10} + ' + str(round(coeff_multi[1], 2)) + '$ (multi)',
            linewidth=2)

    ax = pt.gca()
    ax.set_ylim((0.5, 4))
    ax.set_xlabel('$\mathregular{U_{10} (10-min-average) [m/s]}$', fontsize=12)
    ax.set_ylabel('$\mathregular{U_{eff} [m/s]}$', fontsize=12)
    pt.legend(loc='upper right', prop={'size': 9})
    pt.tight_layout()
    pt.savefig(os.path.join('results', 'LES_sensitivity', 'ueffmulti' + str(int(q)) + 'kgh.png'), dpi=300)
    pt.close()


def plot_ueff_fittingarea(q, u10_est_area, uefflist_area, coeff_area, pix_res):
    u10range = np.arange(np.min(np.array(u10_est_area)), np.max(np.array(u10_est_area)) + 0.1, 0.1)
    pt.plot(u10range, 0.33 * u10range + 0.45, '-', color='black', label='$0.33U_{10} + 0.45$', linewidth=1)
    # pt.plot(u10range, 0.34 * u10range + 0.44, '-', color='black', label='$0.34U_{10} + 0.44$', linewidth=1)
    color = ["#" + ''.join([random.choice('0123456789ABCDEF') for i in range(3)]) for j in range(5)]
    sq_size = [1, 3, 5, 9, 15]  # number of pixels for each
    for plume in range(len(coeff_area)):
        pt.plot(u10_est_area[plume], uefflist_area[plume], ".", color=color[plume])
        pt.plot(u10range, coeff_area[plume][0] * u10range + coeff_area[plume][1], '-', color=color[plume],
                label='$' + str(round(coeff_area[plume][0], 2)) + 'U_{10} + ' + str(
                    round(coeff_area[plume][1], 2)) + '$ $(' + str(sq_size[plume] * pix_res) + 'x' + str(
                    sq_size[plume] * pix_res) + 'm^2)$', linewidth=2)
    ax = pt.gca()
    ax.set_ylim((0.5, 4))
    ax.set_xlabel('$\mathregular{U_{10} (10-min-average) [m/s]}$', fontsize=12)
    ax.set_ylabel('$\mathregular{U_{eff} [m/s]}$', fontsize=12)
    pt.legend(loc='upper right', prop={'size': 11})
    pt.tight_layout()
    pt.savefig(os.path.join('results', 'LES_sensitivity', 'ueffarea' + str(int(q)) + 'kgh.png'), dpi=300)
    pt.close()

def _format_polar_ax(ax, szalist):
    ax.set_theta_direction(-1)
    ax.set_theta_offset(np.pi / 2.0)
    ax.set_xticks(
        np.linspace(0, np.radians(315), 8),
        labels=[90, 45, 0, -45, -90, -135, 180, 135],
    )
    ax.set_yticks(np.linspace(0, 60, 7))
    ax.set_ylim(0, np.nanmax(np.array(szalist)))
    ax.tick_params(axis="both", which="major", labelsize=14)


def plot_ueff_polar(
    slopelist,
    interceptlist,
    pod_list,
    samp3down,
    samp3up,
    szalist,
    saalist,
):
    SZA, SAA = np.meshgrid(np.array(szalist), np.array(saalist))
    r = SZA
    theta = np.radians(90 - SAA)

    cmap_seq = pt.get_cmap("inferno")
    cmap_div = pt.get_cmap("coolwarm")

    # ---------- Slope plot ----------
    slope_vmin, slope_vmax = np.nanmin(slopelist), np.nanmax(slopelist)
    colors = np.array(slopelist).T
    ax = pt.subplot(111, projection="polar")
    levels = np.linspace(slope_vmin, slope_vmax, 200)
    ax.contourf(theta, r, colors, levels=levels, cmap=cmap_seq)
    sm = mpl.cm.ScalarMappable(
        norm=Normalize(vmin=slope_vmin, vmax=slope_vmax), cmap=cmap_seq
    )
    sm.set_array([])
    cbar = pt.colorbar(sm, ax=ax, pad=0.07)
    cbar.ax.set_ylabel("$U_{eff}$ slope", rotation=270, fontsize=16)
    cbar.ax.get_yaxis().labelpad = 20
    cbar.ax.tick_params(labelsize=14)
    _format_polar_ax(ax, szalist)
    pt.tight_layout()
    pt.savefig(os.path.join("results", "LES_sensitivity", "ueffpolar_slope.png"))
    pt.close()

    # ---------- Intercept plot ----------
    intercept_vmin, intercept_vmax = (
        np.nanmin(interceptlist),
        np.nanmax(interceptlist),
    )
    colors = np.array(interceptlist).T
    ax = pt.subplot(111, projection="polar")
    levels = np.linspace(intercept_vmin, intercept_vmax, 200)
    ax.contourf(theta, r, colors, levels=levels, cmap=cmap_seq)
    sm = mpl.cm.ScalarMappable(
        norm=Normalize(vmin=intercept_vmin, vmax=intercept_vmax),
        cmap=cmap_seq,
    )
    sm.set_array([])
    cbar = pt.colorbar(sm, ax=ax)
    cbar.ax.set_ylabel("$U_{eff}$ intercept", rotation=270, fontsize=16)
    cbar.ax.get_yaxis().labelpad = 20
    cbar.ax.tick_params(labelsize=14)
    _format_polar_ax(ax, szalist)
    pt.tight_layout()
    pt.savefig(os.path.join("results", "LES_sensitivity", "ueffpolar_intercept.png"))
    pt.close()

    # ---------- Ueff 3 m/s ----------
    ueff = np.array(slopelist) * 3 + np.array(interceptlist)
    ueff_vmin, ueff_vmax = np.nanmin(ueff), np.nanmax(ueff)
    colors = ueff.T
    ax = pt.subplot(111, projection="polar")
    levels = np.linspace(ueff_vmin, ueff_vmax, 200)
    ax.contourf(theta, r, colors, levels=levels, cmap=cmap_seq)
    sm = mpl.cm.ScalarMappable(
        norm=Normalize(vmin=ueff_vmin, vmax=ueff_vmax), cmap=cmap_seq
    )
    sm.set_array([])
    cbar = pt.colorbar(sm, ax=ax)
    cbar.ax.set_ylabel("$U_{eff}$ [U10 = 3 m/s]", rotation=270, fontsize=16)
    cbar.ax.get_yaxis().labelpad = 20
    cbar.ax.tick_params(labelsize=14)
    _format_polar_ax(ax, szalist)
    pt.tight_layout()
    pt.savefig(os.path.join("results", "LES_sensitivity", "ueffpolar_abs3ms.png"))
    pt.close()

    # ---------- Normalized Ueff ----------
    for u10 in range(1, 10):
        u2 = np.array(slopelist) * u10 + np.array(interceptlist)
        u2 = u2 / u2[0]
        colors = u2.T

        ax = pt.subplot(111, projection="polar")
        norm = TwoSlopeNorm(vmin=0.95, vcenter=1.0, vmax=1.3)
        levels = np.linspace(0.95, 1.3, 200)
        ax.contourf(theta, r, colors, levels=levels, cmap=cmap_div, norm=norm)

        CS = ax.contour(
            theta, r, colors, levels=[0.8, 0.9, 1.1, 1.2], colors="k", linewidths=2
        )
        pt.clabel(CS, fmt="%.1f", fontsize=10)

        sm = mpl.cm.ScalarMappable(norm=norm, cmap=cmap_div)
        sm.set_array([])
        cbar = pt.colorbar(
            sm,
            ax=ax,
            ticks=[0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3],
            extend="both",
        )
        cbar.ax.set_ylabel(
            f"$U_{{eff}}(SZA,SAA)/U_{{eff}}(0,0)$ [U10={u10} m/s]",
            rotation=270,
            fontsize=16,
        )
        cbar.ax.get_yaxis().labelpad = 20
        cbar.ax.tick_params(labelsize=14)

        _format_polar_ax(ax, szalist)
        pt.tight_layout()
        pt.savefig(
            os.path.join("results", "LES_sensitivity", f"ueffpolar_{u10}ms.png")
        )
        pt.close()

    # ---------- PoD ----------
    colors = np.array(pod_list).T
    ax = pt.subplot(111, projection="polar")
    levels = np.linspace(0.27, 0.51, 200)
    ax.contourf(theta, r, colors, levels=levels, cmap=cmap_seq)
    sm = mpl.cm.ScalarMappable(
        norm=Normalize(vmin=0.27, vmax=0.51), cmap=cmap_seq
    )
    sm.set_array([])
    cbar = pt.colorbar(sm, ax=ax)
    cbar.ax.set_ylabel("PoD", rotation=270, fontsize=16)
    cbar.ax.get_yaxis().labelpad = 20
    cbar.ax.tick_params(labelsize=14)
    _format_polar_ax(ax, szalist)
    pt.tight_layout()
    pt.savefig(os.path.join("results", "LES_sensitivity", "PoDpolar.png"))
    pt.close()

    # ---------- Samples below / above 3 m/s ----------
    for samp, label, fname in [
        (samp3down, "PoD ratio nadir [U10 < 3 m/s]", "samples_3msdown.png"),
        (samp3up, "PoD ratio nadir [U10 > 3 m/s]", "samples_3msup.png"),
    ]:
        sampnorm = samp / samp[0, 0]
        colors = sampnorm.T
        ax = pt.subplot(111, projection="polar")
        levels = np.linspace(np.nanmin(sampnorm), np.nanmax(sampnorm), 200)
        ax.contourf(theta, r, colors, levels=levels, cmap=cmap_seq)
        sm = mpl.cm.ScalarMappable(
            norm=Normalize(vmin=np.nanmin(sampnorm), vmax=np.nanmax(sampnorm)),
            cmap=cmap_seq,
        )
        sm.set_array([])
        cbar = pt.colorbar(sm, ax=ax)
        cbar.ax.set_ylabel(label, rotation=270, fontsize=16)
        cbar.ax.get_yaxis().labelpad = 20
        cbar.ax.tick_params(labelsize=14)
        _format_polar_ax(ax, szalist)
        pt.tight_layout()
        pt.savefig(os.path.join("results", "LES_sensitivity", fname))
        pt.close()

def plot_xch4simulation(xch4, pix_res, q, filelut, index):
    cmap = matplotlib.colormaps.get_cmap('plasma')
    cmap.set_bad(color='white')  # NaN values will be presented as red
    pt.imshow(xch4, cmap=cmap, vmin=0, vmax=100)
    cbar = pt.colorbar()
    cbar.ax.get_yaxis().labelpad = 15
    cbar.ax.set_ylabel('$\mathregular{\Delta XCH_4}$ [ppb]', rotation=270, fontsize=14)
    cbar.ax.tick_params(labelsize=14)
    scalebar = ScaleBar(pix_res[0], "m", length_fraction=0.25)
    ax = pt.gca()
    ax.add_artist(scalebar)
    ax.axis('off')
    pt.tight_layout()
    pt.savefig(
        os.path.join('results', 'LES_sensitivity', 'xch4_Q' + str(q) + '_' + filelut + '_' + str(index) + '.png'))
    pt.close()


def plot_xch4(XCH4, pixel_res, plot_snapshots, resultsfolder, labelname, plumeind=None):
    cmap = matplotlib.colormaps.get_cmap('plasma')
    cmap.set_bad(color='white')  # NaN values will be presented as red
    # select one frame, to plot the total column methane concentration enhancement for Q, with the unit of ppb
    for i in plot_snapshots:
        pt.imshow(XCH4[i, :, :] * 1e9, cmap=cmap, vmin=0, vmax=1000)
        im_ratio = XCH4[i, :, :].shape[0] / XCH4[i, :, :].shape[1]
        cbar = pt.colorbar(fraction=0.047 * im_ratio)
        cbar.ax.get_yaxis().labelpad = 15
        cbar.ax.set_ylabel('$\Delta XCH4 (ppb)$', rotation=270, fontsize=18)
        cbar.ax.tick_params(labelsize=18)
        scalebar = ScaleBar(pixel_res, "m", length_fraction=0.25)
        ax = pt.gca()
        ax.add_artist(scalebar)
        ax.axis('off')
        pt.tight_layout()
        if plumeind:
            pt.savefig(os.path.join(resultsfolder, 'XCH4_' + str(plumeind) + '_' + str(i) + labelname + '.png'))
        else:
            pt.savefig(os.path.join(resultsfolder, 'XCH4_' + str(i) + labelname + '.png'))
        # pt.clim(0, 10)
        # if plumeind:
        #     pt.savefig(os.path.join(resultsfolder, 'XCH4zoom_' + str(plumeind) + '_' + str(i) + labelname + '.png'))
        # else:
        #     pt.savefig(os.path.join(resultsfolder, 'XCH4zoom_' + str(i) + labelname + '.png'))
        pt.close()
        # np.save(os.path.join(resultsfolder, 'XCH4_' + str(plumeind) + '_' + str(i) + labelname + '.npy'),XCH4)
        # XCH4nadir = np.load('/home/gorronyo/Shared//CH4unc/results/LES_sensitivity/XCH4_86pointsourceQ3000.npy')
        # pt.imshow((XCH4[i, :, :]-XCH4nadir[i, :, :]) * 1e9, cmap='seismic', vmin=-400, vmax=400)
        # cbar = pt.colorbar(fraction=0.047 * im_ratio)
        # cbar.ax.get_yaxis().labelpad = 15
        # cbar.ax.set_ylabel('$\Delta XCH4 -\Delta XCH4 nadir (ppb)$', rotation=270, fontsize=14)
        # cbar.ax.tick_params(labelsize=14)
        # scalebar = ScaleBar(pixel_res, "m", length_fraction=0.25)
        # ax = pt.gca()
        # ax.add_artist(scalebar)
        # ax.axis('off')
        # pt.tight_layout()
        # if plumeind:
        #     pt.savefig(os.path.join(resultsfolder, 'XCH4_' + str(plumeind) + '_' + str(i) + labelname + 'nadirdiff.png'))
        # else:
        #     pt.savefig(os.path.join(resultsfolder, 'XCH4_' + str(i) + labelname + 'nadirdiff.png'))


def plot_u10(u10, pixel_res, plot_snapshots, resultsfolder, labelname):
    for i in plot_snapshots:
        pt.imshow(u10[i], vmin=0)
        cbar = pt.colorbar()
        cbar.ax.get_yaxis().labelpad = 30
        cbar.ax.set_ylabel('$U_{10} (m/s)$', rotation=270, fontsize=14)
        cbar.ax.tick_params(labelsize=14)
        scalebar = ScaleBar(pixel_res, "m", length_fraction=0.25)
        ax = pt.gca()
        ax.add_artist(scalebar)
        ax.axis('off')
        # pt.clim(0, 3)
        pt.savefig(os.path.join(resultsfolder, 'U10map_' + str(i) + labelname + '.png'))
        pt.close()


def plot_vmr_2Dprojection(VMR, resultsfolder, labelname, plot_snapshots, pixel_res, plumeind=None):
    # we do not store the VMR in the class. Just call it on the fly.
    for i in plot_snapshots:
        pt.imshow(np.flip(np.sum(VMR[i, :, :, :], axis=2), axis=0), vmin=0)
        cbar = pt.colorbar()
        cbar.ax.get_yaxis().labelpad = 30
        cbar.ax.set_ylabel('$\sum_{z} VMR$', rotation=270, fontsize=14)
        cbar.ax.tick_params(labelsize=14)
        scalebar = ScaleBar(pixel_res, "m", length_fraction=0.25)
        ax = pt.gca()
        ax.add_artist(scalebar)
        ax.axis('off')
        pt.clim(0, 0.1)
        if plumeind:
            pt.savefig(os.path.join(resultsfolder, 'VMR_sumx_' + str(plumeind) + '_' + str(i) + labelname + '.png'))
        else:
            pt.savefig(os.path.join(resultsfolder, 'VMR_sumx_' + str(i) + labelname + '.png'))
        pt.close()

        pt.imshow(np.flip(np.sum(VMR[i, :, :, :], axis=1), axis=0), vmin=0)
        cbar = pt.colorbar()
        cbar.ax.get_yaxis().labelpad = 30
        cbar.ax.set_ylabel('$\sum_{z} VMR$', rotation=270, fontsize=14)
        cbar.ax.tick_params(labelsize=14)
        scalebar = ScaleBar(pixel_res, "m", length_fraction=0.25)
        ax = pt.gca()
        ax.add_artist(scalebar)
        ax.axis('off')
        pt.clim(0, 0.1)
        if plumeind:
            pt.savefig(os.path.join(resultsfolder, 'VMR_sumy_' + str(plumeind) + '_' + str(i) + labelname + '.png'))
        else:
            pt.savefig(os.path.join(resultsfolder, 'VMR_sumy_' + str(i) + labelname + '.png'))
        pt.close()


def plot_methanemass(mass_methane_frame, resultsfolder, labelname, plumeind=None):
    # plot the total mass of methane time series
    t = mass_methane_frame.shape[0]
    pt.plot(np.arange(0, 0.5 * t, 0.5), mass_methane_frame / 1000000)
    pt.xlabel('min', fontsize=14)
    pt.ylabel('total mass of methane(kg $x10^6$)', fontsize=14)
    pt.tick_params(axis='y', labelsize=14)
    pt.tick_params(axis="x", labelsize=14)
    if plumeind:
        pt.savefig(os.path.join(resultsfolder, 'IME' + str(plumeind) + labelname + '.png'))
    else:
        pt.savefig(os.path.join(resultsfolder, 'IME' + labelname + '.png'))
    pt.xlim((0.5, 2.5))
    pt.ylim((mass_methane_frame[1] / 1000000, mass_methane_frame[5] / 1000000))
    pt.plot([0.5, 2.5], [mass_methane_frame[1] / 1000000, mass_methane_frame[5] / 1000000], 'r')
    if plumeind:
        pt.savefig(os.path.join(resultsfolder, 'IMEzoom' + str(plumeind) + labelname + '.png'))
    else:
        pt.savefig(os.path.join(resultsfolder, 'IMEzoom' + labelname + '.png'))
    pt.close()
