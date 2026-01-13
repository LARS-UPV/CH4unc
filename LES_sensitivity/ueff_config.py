noise = 50  # noise in ppb.
# noise = 300  # noise in ppb.
pix_res = (20, 20)  # meters of pixel spatial resolution in x.y

q0 = 100  # reference value at which simulations are scaled.
sc_factor = 30  # multiplied to q0 will define the simulated flux rates
q = q0 * sc_factor

# LIST OF SIMULATIONS!!!!!
lutpathlist = [
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run2ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run2ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run2ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run2ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run2ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run2ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run2ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run2ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run3ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run3ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run3ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run3ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run3ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run3ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run3ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run3ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run4ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run4ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run4ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run4ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run4ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run4ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run4ms5/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run4ms5/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run5ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run5ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run5ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run5ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run6ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run6ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run6ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run6ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run7ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run7ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run7ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run7ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run8ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run8ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run8ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run8ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run10ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0multisource/WRF/test/em_les/em_les_run10ms/auxhist24_d02_0001-01-01_00_30_00"],
    ["/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run10ms/auxhist24_d02_0001-01-01_00_00_00",
     "/home/wrfshared/WRF_gorrono/WRF_4.7.0areasource/WRF/test/em_les/em_les_run10ms/auxhist24_d02_0001-01-01_00_30_00"],
]


# # We get all the samples from the 30 min to 1hour simulation: i.e. 30 samples separated 30 seconds.
snapshotindiceslist = [range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2)]

lutres = 20 # horizontal pixel size
hres = 20  # altitude resolution of the simulation