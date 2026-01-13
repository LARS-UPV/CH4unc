noise = 50  # noise in ppb.
pix_res = (20, 20)  # meters of pixel spatial resolution in x.y

q0 = 100  # reference value at which simulations are scaled.
sc_factor = 30  # multiplied to q0 will define the simulated flux rates
q = q0 * sc_factor

# LIST OF SIMULATIONS!!!!!
lutbase = HERE_YOUR FILE LOCATION OF SIMULATIONS FROM ZENODO https://doi.org/10.5281/zenodo.18161182
lutpathlist = [
    [os.path.join(lutbase,"multisource_simulations/ugeo_2ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_2ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_2ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_2ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_2ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_2ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_2ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_2ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_3ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_3ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_3ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_3ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_3ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_3ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_3ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_3ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_4ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_4ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_4ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_4ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_4ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_4ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_4ms5/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_4ms5/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_5ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_5ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_5ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_5ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_6ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_6ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_6ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_6ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_7ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_7ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_7ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_7ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_8ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_8ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_8ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_8ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"multisource_simulations/ugeo_10ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"multisource_simulations/ugeo_10ms/auxhist24_d02_0001-01-01_00_30_00")],
    [os.path.join(lutbase,"areasource_simulations/areasource_ugeo_10ms/auxhist24_d02_0001-01-01_00_00_00"),
     os.path.join(lutbase,"areasource_simulations/areasource_ugeo_10ms/auxhist24_d02_0001-01-01_00_30_00")],
]


# # We get all the samples from the 30 min to 1hour simulation: i.e. 30 samples separated 60 seconds.
snapshotindiceslist = [range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2), range(60, 120, 2),
                       range(60, 120, 2), range(60, 120, 2)]

lutres = 20 # horizontal pixel size
hres = 20  # altitude resolution of the simulation
