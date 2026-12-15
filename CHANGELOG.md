# CHANGELOG

<!-- version list -->

## v9.73.0 (2026-12-15)

### Bug Fixes

- **microphonics**: Clean up after stop and skip stale delayed parse
  ([#504](https://github.com/slaclab/sc_linac_physics/pull/504),
  [`21f6ddb`](https://github.com/slaclab/sc_linac_physics/commit/21f6ddbc2ca96a8b978f9438423c12d991bcc0d5))

### Features

- **field-emission**: Read runs from a run list and a per-run archiver cache
  ([#513](https://github.com/slaclab/sc_linac_physics/pull/513),
  [`694de65`](https://github.com/slaclab/sc_linac_physics/commit/694de65fec900dc799faa30988adb36cc3c07295))

### Refactoring

- **microphonics**: Run acquisitions without a QThread
  ([#504](https://github.com/slaclab/sc_linac_physics/pull/504),
  [`21f6ddb`](https://github.com/slaclab/sc_linac_physics/commit/21f6ddbc2ca96a8b978f9438423c12d991bcc0d5))


## v9.72.0 (2026-12-15)

### Bug Fixes

- **archiver**: Let get_logger reach DEBUG, make it once, and count disk reads truly
  ([#511](https://github.com/slaclab/sc_linac_physics/pull/511),
  [`2e8fb0a`](https://github.com/slaclab/sc_linac_physics/commit/2e8fb0a501a5d419866a8e43cd423792b2703a89))

### Documentation

- Say what these comments mean in plain words
  ([#511](https://github.com/slaclab/sc_linac_physics/pull/511),
  [`2e8fb0a`](https://github.com/slaclab/sc_linac_physics/commit/2e8fb0a501a5d419866a8e43cd423792b2703a89))

### Features

- **archiver**: Log fetches, retries and cache use
  ([#511](https://github.com/slaclab/sc_linac_physics/pull/511),
  [`2e8fb0a`](https://github.com/slaclab/sc_linac_physics/commit/2e8fb0a501a5d419866a8e43cd423792b2703a89))

- **fault-count**: Show which month is loading and from where
  ([#512](https://github.com/slaclab/sc_linac_physics/pull/512),
  [`4a727ed`](https://github.com/slaclab/sc_linac_physics/commit/4a727edc321ec320eed8b772c497571df5cec631))

### Performance Improvements

- **cavity-display**: Read fault history through ArchiverStore
  ([#510](https://github.com/slaclab/sc_linac_physics/pull/510),
  [`f7a0f75`](https://github.com/slaclab/sc_linac_physics/commit/f7a0f7578b7f989e81faae6a9b5767314608c4fb))


## v9.71.0 (2026-12-14)

### Bug Fixes

- **archiver**: Treat unreadable cache paths as misses, read naive window times as Pacific
  ([#499](https://github.com/slaclab/sc_linac_physics/pull/499),
  [`027a4ef`](https://github.com/slaclab/sc_linac_physics/commit/027a4efda19c81d2c26e2f0d79048ce49554c434))

- **q0**: Show linregress n/a when its heat load is not positive; filter the fit window once
  ([#487](https://github.com/slaclab/sc_linac_physics/pull/487),
  [`32ffb2d`](https://github.com/slaclab/sc_linac_physics/commit/32ffb2d1fde96237fde5a9c249e57f26688b36b1))

### Documentation

- **q0**: Explain the linregress Q0 and the sigma beside the official Q0
  ([#487](https://github.com/slaclab/sc_linac_physics/pull/487),
  [`32ffb2d`](https://github.com/slaclab/sc_linac_physics/commit/32ffb2d1fde96237fde5a9c249e57f26688b36b1))

### Features

- **archiver**: Cache exact windows in ArchiverStore
  ([#499](https://github.com/slaclab/sc_linac_physics/pull/499),
  [`027a4ef`](https://github.com/slaclab/sc_linac_physics/commit/027a4efda19c81d2c26e2f0d79048ce49554c434))

- **q0**: Show the linregress Q0 and a sigma beside the official Q0
  ([#487](https://github.com/slaclab/sc_linac_physics/pull/487),
  [`32ffb2d`](https://github.com/slaclab/sc_linac_physics/commit/32ffb2d1fde96237fde5a9c249e57f26688b36b1))


## v9.70.0 (2026-12-14)

### Bug Fixes

- **q0**: Bind fit regions to the plotted calibration or measurement
  ([#486](https://github.com/slaclab/sc_linac_physics/pull/486),
  [`58a68cb`](https://github.com/slaclab/sc_linac_physics/commit/58a68cb99ac8b5a57325851d9e57de7e4771d53a))

- **q0**: Open the Q0 plot window when Q0 can't be calculated
  ([#486](https://github.com/slaclab/sc_linac_physics/pull/486),
  [`58a68cb`](https://github.com/slaclab/sc_linac_physics/commit/58a68cb99ac8b5a57325851d9e57de7e4771d53a))

### Features

- **q0**: Draggable fit regions on the Q0 and calibration plots
  ([#486](https://github.com/slaclab/sc_linac_physics/pull/486),
  [`58a68cb`](https://github.com/slaclab/sc_linac_physics/commit/58a68cb99ac8b5a57325851d9e57de7e4771d53a))

### Testing

- **q0**: Use two-sample fit windows in the region tests
  ([#486](https://github.com/slaclab/sc_linac_physics/pull/486),
  [`58a68cb`](https://github.com/slaclab/sc_linac_physics/commit/58a68cb99ac8b5a57325851d9e57de7e4771d53a))


## v9.69.0 (2026-12-14)

### Bug Fixes

- **archiver**: Count a cache path that can't be checked as a miss
  ([#498](https://github.com/slaclab/sc_linac_physics/pull/498),
  [`a9741fd`](https://github.com/slaclab/sc_linac_physics/commit/a9741fd614accc6ac3cec3eb6a2ba316756692dd))

- **deps**: Require pyarrow 14.0.1 or later
  ([#498](https://github.com/slaclab/sc_linac_physics/pull/498),
  [`a9741fd`](https://github.com/slaclab/sc_linac_physics/commit/a9741fd614accc6ac3cec3eb6a2ba316756692dd))

- **q0**: Refuse a Q0 measurement with a fit window before any PV write
  ([#485](https://github.com/slaclab/sc_linac_physics/pull/485),
  [`e3bd7f8`](https://github.com/slaclab/sc_linac_physics/commit/e3bd7f869ed38e8bf9e4c0fe5fba5f4a59bdf0ec))

- **q0**: Refuse to save Q0 results while the calibration has a fit window
  ([#485](https://github.com/slaclab/sc_linac_physics/pull/485),
  [`e3bd7f8`](https://github.com/slaclab/sc_linac_physics/commit/e3bd7f869ed38e8bf9e4c0fe5fba5f4a59bdf0ec))

- **q0**: Reject fit windows holding fewer than two samples
  ([#485](https://github.com/slaclab/sc_linac_physics/pull/485),
  [`e3bd7f8`](https://github.com/slaclab/sc_linac_physics/commit/e3bd7f869ed38e8bf9e4c0fe5fba5f4a59bdf0ec))

- **utils**: Add report_status/report_progress that survive task deletion
  ([#503](https://github.com/slaclab/sc_linac_physics/pull/503),
  [`9df50fe`](https://github.com/slaclab/sc_linac_physics/commit/9df50feb3a3f5db07671c34b22ca28961ce5a7a6))

### Features

- **archiver**: Add ArchiverStore, a Parquet cache of finished months
  ([#498](https://github.com/slaclab/sc_linac_physics/pull/498),
  [`a9741fd`](https://github.com/slaclab/sc_linac_physics/commit/a9741fd614accc6ac3cec3eb6a2ba316756692dd))

- **q0**: Fit dLL/dt to a time window of a run's liquid level data
  ([#485](https://github.com/slaclab/sc_linac_physics/pull/485),
  [`e3bd7f8`](https://github.com/slaclab/sc_linac_physics/commit/e3bd7f869ed38e8bf9e4c0fe5fba5f4a59bdf0ec))

### Refactoring

- **utils**: Add BackgroundTask to run blocking calls off the Qt main thread
  ([#503](https://github.com/slaclab/sc_linac_physics/pull/503),
  [`9df50fe`](https://github.com/slaclab/sc_linac_physics/commit/9df50feb3a3f5db07671c34b22ca28961ce5a7a6))


## v9.68.1 (2026-11-25)

### Bug Fixes

- **logger**: Old retry arguments still work by position, and warn before the cache check
  ([#482](https://github.com/slaclab/sc_linac_physics/pull/482),
  [`e5c00a1`](https://github.com/slaclab/sc_linac_physics/commit/e5c00a1179516e73facbcef734e56f6358b44bb2))

### Refactoring

- **logger**: Drop the file-handler retry and the chmod calls
  ([#482](https://github.com/slaclab/sc_linac_physics/pull/482),
  [`e5c00a1`](https://github.com/slaclab/sc_linac_physics/commit/e5c00a1179516e73facbcef734e56f6358b44bb2))


## v9.68.0 (2026-11-24)

### Bug Fixes

- **cli**: Correct Passive and Average wording in sc-pv-info
  ([#536](https://github.com/slaclab/sc_linac_physics/pull/536),
  [`be6966b`](https://github.com/slaclab/sc_linac_physics/commit/be6966b065b736d46703057b2d4abbe220c6b414))

### Features

- **cli**: Show SCAN, and ALG/N for compress records, in sc-pv-info
  ([#536](https://github.com/slaclab/sc_linac_physics/pull/536),
  [`be6966b`](https://github.com/slaclab/sc_linac_physics/commit/be6966b065b736d46703057b2d4abbe220c6b414))


## v9.67.4 (2026-11-23)

### Bug Fixes

- **sim**: Restore amplitude on interlock reset after RFSTATE is written
  ([#535](https://github.com/slaclab/sc_linac_physics/pull/535),
  [`4da2144`](https://github.com/slaclab/sc_linac_physics/commit/4da21441fbac1335e208b976a8453c4949b13fdd))


## v9.67.3 (2026-11-18)

### Documentation

- Say what these comments mean in plain words
  ([#507](https://github.com/slaclab/sc_linac_physics/pull/507),
  [`1796534`](https://github.com/slaclab/sc_linac_physics/commit/17965344eeb7adfc1f3940674bbfb029594d93c4))

### Refactoring

- **sc-linac**: Add LazyPV and use it in piezo, rack, decarad, magnet, cryomodule
  ([#507](https://github.com/slaclab/sc_linac_physics/pull/507),
  [`1796534`](https://github.com/slaclab/sc_linac_physics/commit/17965344eeb7adfc1f3940674bbfb029594d93c4))

- **sc-linac**: Use LazyPV for all 47 lazy PVs in cavity.py
  ([#508](https://github.com/slaclab/sc_linac_physics/pull/508),
  [`cef5594`](https://github.com/slaclab/sc_linac_physics/commit/cef559432e01842451561a2c1fa089ab8d2009f3))

- **sc-linac**: Use LazyPV for the lazy PVs in ssa.py and stepper.py
  ([#509](https://github.com/slaclab/sc_linac_physics/pull/509),
  [`6625622`](https://github.com/slaclab/sc_linac_physics/commit/662562259e476a8d5aa309777f15f4d5207f1ec7))


## v9.67.2 (2026-11-18)

### Bug Fixes

- **q0**: Only flag running workers on RF or calibration abort
  ([#444](https://github.com/slaclab/sc_linac_physics/pull/444),
  [`8aed815`](https://github.com/slaclab/sc_linac_physics/commit/8aed81599f291eb87c10a522c54781b43b1cd723))

- **q0**: Raise a clear error when valveParams is not set
  ([#421](https://github.com/slaclab/sc_linac_physics/pull/421),
  [`ffd01ea`](https://github.com/slaclab/sc_linac_physics/commit/ffd01ea7bb73a757322ebb3ccd72c378252adad9))

### Documentation

- Tell contributors to open PRs from slaclab branches, not forks
  ([#522](https://github.com/slaclab/sc_linac_physics/pull/522),
  [`6fe1bf0`](https://github.com/slaclab/sc_linac_physics/commit/6fe1bf0ae6e625fd923e7a1247a4ae742c1ba9cb))

- **q0**: Correct calibration defaults, Q0 formula and file paths
  ([#420](https://github.com/slaclab/sc_linac_physics/pull/420),
  [`34b17cc`](https://github.com/slaclab/sc_linac_physics/commit/34b17cc3208626156d02eb2e111668d8370122ab))

- **q0**: Cut q0.md to a short reference that links the explainer
  ([#420](https://github.com/slaclab/sc_linac_physics/pull/420),
  [`34b17cc`](https://github.com/slaclab/sc_linac_physics/commit/34b17cc3208626156d02eb2e111668d8370122ab))

- **q0**: Cut q0.md to a short reference; explainer tells the story
  ([#420](https://github.com/slaclab/sc_linac_physics/pull/420),
  [`34b17cc`](https://github.com/slaclab/sc_linac_physics/commit/34b17cc3208626156d02eb2e111668d8370122ab))

- **q0**: Name the MANIFEST.in rule that ships the JSON data
  ([#420](https://github.com/slaclab/sc_linac_physics/pull/420),
  [`34b17cc`](https://github.com/slaclab/sc_linac_physics/commit/34b17cc3208626156d02eb2e111668d8370122ab))

- **q0**: State the 80 W drift run and wheel contents
  ([#420](https://github.com/slaclab/sc_linac_physics/pull/420),
  [`34b17cc`](https://github.com/slaclab/sc_linac_physics/commit/34b17cc3208626156d02eb2e111668d8370122ab))

- **rf-commissioning**: Drop the COMPLETE sign-off CHECK question
  ([#529](https://github.com/slaclab/sc_linac_physics/pull/529),
  [`1d6204c`](https://github.com/slaclab/sc_linac_physics/commit/1d6204c2095d8f28608342e08a1938121e625fff))

- **rf-commissioning**: Fold stale package docs into the app page and delete them
  ([#529](https://github.com/slaclab/sc_linac_physics/pull/529),
  [`1d6204c`](https://github.com/slaclab/sc_linac_physics/commit/1d6204c2095d8f28608342e08a1938121e625fff))

- **rf-commissioning**: Move stale package docs into the app page
  ([#529](https://github.com/slaclab/sc_linac_physics/pull/529),
  [`1d6204c`](https://github.com/slaclab/sc_linac_physics/commit/1d6204c2095d8f28608342e08a1938121e625fff))

- **rf-commissioning**: Scope the ui/ import note and say when COMPLETE is set
  ([#529](https://github.com/slaclab/sc_linac_physics/pull/529),
  [`1d6204c`](https://github.com/slaclab/sc_linac_physics/commit/1d6204c2095d8f28608342e08a1938121e625fff))


## v9.67.1 (2026-11-12)

### Bug Fixes

- **rf-commissioning**: End Cavity Char at 100% and name the cavity in Re-push Slope
  ([#461](https://github.com/slaclab/sc_linac_physics/pull/461),
  [`2a3c51f`](https://github.com/slaclab/sc_linac_physics/commit/2a3c51f103009158c32c7eafbe8d4600ea445968))

- **rf-commissioning**: End Cavity Characterization at 100% after a push
  ([#461](https://github.com/slaclab/sc_linac_physics/pull/461),
  [`2a3c51f`](https://github.com/slaclab/sc_linac_physics/commit/2a3c51f103009158c32c7eafbe8d4600ea445968))

- **rf-commissioning**: Show which cavity Re-push Slope will push to
  ([#461](https://github.com/slaclab/sc_linac_physics/pull/461),
  [`2a3c51f`](https://github.com/slaclab/sc_linac_physics/commit/2a3c51f103009158c32c7eafbe8d4600ea445968))

### Documentation

- **rf-commissioning**: Fix three claims that don't match the code
  ([#528](https://github.com/slaclab/sc_linac_physics/pull/528),
  [`7604e33`](https://github.com/slaclab/sc_linac_physics/commit/7604e334dee0f81cded51e467e15e1dfb418fc5a))

### Refactoring

- **rf-commissioning**: Use one string for the phase-complete status
  ([#461](https://github.com/slaclab/sc_linac_physics/pull/461),
  [`2a3c51f`](https://github.com/slaclab/sc_linac_physics/commit/2a3c51f103009158c32c7eafbe8d4600ea445968))


## v9.67.0 (2026-11-12)

### Bug Fixes

- **rf_commissioning**: Claim before Stage 1 loads its record; clear stale aborts
  ([#506](https://github.com/slaclab/sc_linac_physics/pull/506),
  [`18378af`](https://github.com/slaclab/sc_linac_physics/commit/18378af246bde7e9f8f0e84889ccf1cf2e3aecec))

- **rf_commissioning**: Refusal message no longer points at a disabled Abort
  ([#506](https://github.com/slaclab/sc_linac_physics/pull/506),
  [`18378af`](https://github.com/slaclab/sc_linac_physics/commit/18378af246bde7e9f8f0e84889ccf1cf2e3aecec))

### Features

- **rf_commissioning**: Hold the cavity across stages and segments
  ([#506](https://github.com/slaclab/sc_linac_physics/pull/506),
  [`18378af`](https://github.com/slaclab/sc_linac_physics/commit/18378af246bde7e9f8f0e84889ccf1cf2e3aecec))

- **rf_commissioning**: One shared Machine, and one tab per cavity at a time
  ([#506](https://github.com/slaclab/sc_linac_physics/pull/506),
  [`18378af`](https://github.com/slaclab/sc_linac_physics/commit/18378af246bde7e9f8f0e84889ccf1cf2e3aecec))


## v9.66.2 (2026-11-12)

### Refactoring

- **rf_commissioning**: Add CommissioningCavity so phases stop calling _auto_tune
  ([#505](https://github.com/slaclab/sc_linac_physics/pull/505),
  [`7d7747e`](https://github.com/slaclab/sc_linac_physics/commit/7d7747e93d5d36ff7d63a464995383c135d06b08))


## v9.66.1 (2026-11-09)

### Bug Fixes

- **cavity-display**: Round to start of next second when 10ms rounding carries
  ([#521](https://github.com/slaclab/sc_linac_physics/pull/521),
  [`e986a64`](https://github.com/slaclab/sc_linac_physics/commit/e986a64fddb2ff2046f64cc64d7d3f0871b37fdf))

### Continuous Integration

- Run tests on stacked PRs whose stack doesn't start at main
  ([#523](https://github.com/slaclab/sc_linac_physics/pull/523),
  [`ae35067`](https://github.com/slaclab/sc_linac_physics/commit/ae3506752fc04359b5156010cd84fb4c9144b466))

- **release**: Push releases with a deploy key, not a personal token
  ([#524](https://github.com/slaclab/sc_linac_physics/pull/524),
  [`30b5eb6`](https://github.com/slaclab/sc_linac_physics/commit/30b5eb6cef1ae39c00b53440062add8bc2a47ac6))

### Documentation

- Correct cavity counts and tidy the README
  ([#527](https://github.com/slaclab/sc_linac_physics/pull/527),
  [`ca55af7`](https://github.com/slaclab/sc_linac_physics/commit/ca55af7bc3b9b14d830e879325f5e11b5bcc83ce))

- Drop the stale CI badge and correct cavity counts
  ([#527](https://github.com/slaclab/sc_linac_physics/pull/527),
  [`ca55af7`](https://github.com/slaclab/sc_linac_physics/commit/ca55af7bc3b9b14d830e879325f5e11b5bcc83ce))

- **readme**: Drop the fork CI-comment claim
  ([#525](https://github.com/slaclab/sc_linac_physics/pull/525),
  [`08521f2`](https://github.com/slaclab/sc_linac_physics/commit/08521f2c89faa88d60ea71916197b93460fe3d51))

- **readme**: Drop the stale CI badge ([#527](https://github.com/slaclab/sc_linac_physics/pull/527),
  [`ca55af7`](https://github.com/slaclab/sc_linac_physics/commit/ca55af7bc3b9b14d830e879325f5e11b5bcc83ce))

- **readme**: Open PRs from branches on slaclab, not forks
  ([#525](https://github.com/slaclab/sc_linac_physics/pull/525),
  [`08521f2`](https://github.com/slaclab/sc_linac_physics/commit/08521f2c89faa88d60ea71916197b93460fe3d51))

- **rf-commissioning**: Record why the rack check refuses when auto setup doesn't
  ([#526](https://github.com/slaclab/sc_linac_physics/pull/526),
  [`0ab0f17`](https://github.com/slaclab/sc_linac_physics/commit/0ab0f1763e666205a5889c4c4f8a4f2cf067ae79))


## v9.66.0 (2026-11-06)

### Bug Fixes

- **sim**: HL stepper moves follow the response curve across bins
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

- **tuning**: Harden sc-hl-tuner-curves fit against resets and bad samples
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

### Documentation

- **tuning**: Drop the refit command from TunerResponse's docstring
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

### Features

- **sim**: Serve rack FREQ_OFFSET and mark CHIRP:DF invalid outside the chirp window
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

- **tuning**: Package HL tuner response curves and add sc-hl-tuner-curves
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

- **tuning**: Refuse move_to_resonance on a nonzero rack FREQ_OFFSET; add curve-based tuning guard
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))

### Refactoring

- **tuning**: Drop sc-hl-tuner-curves, keep only the packaged curves
  ([#480](https://github.com/slaclab/sc_linac_physics/pull/480),
  [`12ef955`](https://github.com/slaclab/sc_linac_physics/commit/12ef955d62ce2b3e59e0cda80b5ba34e415fb342))


## v9.65.1 (2026-11-06)

### Bug Fixes

- **rf-commissioning**: Drop a stale cavity on a failed selection; fix the magnet conflict message
  ([#422](https://github.com/slaclab/sc_linac_physics/pull/422),
  [`9e4a9f7`](https://github.com/slaclab/sc_linac_physics/commit/9e4a9f76fa9697db667448e18f76c618d7c26eff))

- **rf-commissioning**: Refuse a header cavity change while a tuning stage runs
  ([#422](https://github.com/slaclab/sc_linac_physics/pull/422),
  [`9e4a9f7`](https://github.com/slaclab/sc_linac_physics/commit/9e4a9f76fa9697db667448e18f76c618d7c26eff))


## v9.65.0 (2026-11-06)

### Bug Fixes

- **rf-commissioning**: Resume during SSA pause resumes the paused run
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

- **rf-commissioning**: Runner fails the phase on any step fault; bridge always finishes
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

### Documentation

- Say what these comments mean in plain words
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

### Features

- **rf-commissioning**: Add PhaseRun, one step loop for every phase
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

- **rf-commissioning**: Add RunnerBridge, PhaseRun on a daemon thread
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

### Refactoring

- **rf-commissioning**: PhaseBase.run() runs through PhaseRun
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))

- **rf-commissioning**: Run SSA calibration through PhaseRun and RunnerBridge
  ([#419](https://github.com/slaclab/sc_linac_physics/pull/419),
  [`2b676c0`](https://github.com/slaclab/sc_linac_physics/commit/2b676c0b0c4da81912affc1d857c3272278630e6))


## v9.64.0 (2026-11-06)

### Bug Fixes

- **quench-processing**: Keep the radiation check inside reset_interlocks
  ([#469](https://github.com/slaclab/sc_linac_physics/pull/469),
  [`e03a183`](https://github.com/slaclab/sc_linac_physics/commit/e03a183f235572ff6cd7cf5334cb0706b81c5063))

- **rf-commissioning**: Blank the review on cavity change; let Push retry a failed save
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Clearer rack-check refusal, and failure popups that say why
  ([#464](https://github.com/slaclab/sc_linac_physics/pull/464),
  [`e742509`](https://github.com/slaclab/sc_linac_physics/commit/e742509b5f45fbf215e1d934afa66e46dd93e4ea))

- **rf-commissioning**: Confirm the detune gain push before recording it
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Drop the review when the record is reloaded; toolbar status follows the run
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Failure popups show why the step failed
  ([#464](https://github.com/slaclab/sc_linac_physics/pull/464),
  [`e742509`](https://github.com/slaclab/sc_linac_physics/commit/e742509b5f45fbf215e1d934afa66e46dd93e4ea))

- **rf-commissioning**: Keep a live detune gain on record when SAVE fails
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Push the detune gain without waiting on the put; keep the record's wording
  exact ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Read RFTESTSTAT, the with-RF result PV the IOC serves
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Refuse a running with-RF test before setup; time the wait by the clock
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Reserve a PhaseRun before starting it; keep failed attempts in results
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Resume the with-RF wait after a read error; flag IOC assumptions
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Runner fails the phase on any step fault; bridge always finishes
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Say setup_rf raises on out-of-tolerance results
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Say which cavities block the rack DAC zeroing, and what to do
  ([#464](https://github.com/slaclab/sc_linac_physics/pull/464),
  [`e742509`](https://github.com/slaclab/sc_linac_physics/commit/e742509b5f45fbf215e1d934afa66e46dd93e4ea))

- **rf-commissioning**: Start the with-RF test without waiting on the put; note what a failed
  setup_rf left ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf_commissioning**: HL tolerance and probe floor in frequency tuning
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **rf_commissioning**: Let frequency tuning run on H1/H2, flag its limits
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **rf_commissioning**: Let the SSA tab resolve H1 and H2 cryomodules
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **rf_commissioning**: Offer Re-push Slope only after a passing SSA calibration
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **rf_commissioning**: Resolve H1/H2 in every controller, refuse them in frequency tuning
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **rf_commissioning**: Tie Re-push Slope to the cavity the calibration ran on
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))

- **sc_linac**: Check only the operator abort inside reset_interlocks
  ([#469](https://github.com/slaclab/sc_linac_physics/pull/469),
  [`e03a183`](https://github.com/slaclab/sc_linac_physics/commit/e03a183f235572ff6cd7cf5334cb0706b81c5063))

- **sc_linac**: Let an abort stop Cavity.reset_interlocks
  ([#469](https://github.com/slaclab/sc_linac_physics/pull/469),
  [`e03a183`](https://github.com/slaclab/sc_linac_physics/commit/e03a183f235572ff6cd7cf5334cb0706b81c5063))

### Documentation

- Say what these comments mean in plain words
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Cite PUSH_DFGAIN's links; DFGAIN_NEW is copied, not computed
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Cite SAVE_DFGAIN's links; narrow its CHECK to who reads DFGAIN_SAVE
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Drop the old-records note on PiezoWithRFTest
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Explain PUSH_DFGAIN and SAVE_DFGAIN links in plain words
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Point the SAVE_DFGAIN CHECK at CavityCharPhase._push_results, not closed
  #285 ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

### Features

- **rf-commissioning**: Add PhaseRun, one step loop for every phase
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Add RunnerBridge, PhaseRun on a daemon thread
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Piezo with RF asks before re-running a stale setup
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Piezo with RF controller on the shared step runner
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Piezo with RF phase, detune check, start and wait for the test
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Piezo with RF phase, read results and push the reviewed detune gain
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Piezo with RF phase, RF and piezo setup
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Real Piezo with RF tab replaces the placeholder
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Record the with-RF test status; Warning is not passed
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Show setup_rf's cavity status lines in Phase History
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

### Refactoring

- **rf-commissioning**: PhaseBase.run() runs through PhaseRun
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

### Testing

- **rf-commissioning**: Drop the old-record PiezoWithRFTest tests
  ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf-commissioning**: Feed the full-run tests the extra RFTESTSTS read; check the run reached the
  test ([#452](https://github.com/slaclab/sc_linac_physics/pull/452),
  [`c0ac4d0`](https://github.com/slaclab/sc_linac_physics/commit/c0ac4d0f34b4c426c8caf5392d29547a94d2a90e))

- **rf_commissioning**: Pass cryomodule keys, not ints, in controller mocks
  ([#463](https://github.com/slaclab/sc_linac_physics/pull/463),
  [`6102a70`](https://github.com/slaclab/sc_linac_physics/commit/6102a70cfec363111e78cfc374ed56422b6622bf))


## v9.63.0 (2026-11-05)

### Bug Fixes

- **rf-commissioning**: Reserve a PhaseRun before starting it; keep failed attempts in results
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

- **rf-commissioning**: Resume during piezo pre-RF pause resumes the paused run
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

- **rf-commissioning**: Runner fails the phase on any step fault; bridge always finishes
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

### Continuous Integration

- Run the size check and explainer preview on stacked PRs too
  ([#501](https://github.com/slaclab/sc_linac_physics/pull/501),
  [`a4b10e1`](https://github.com/slaclab/sc_linac_physics/commit/a4b10e1ed31d58d59f6ec67c20fbbb87805538ad))

### Documentation

- **claude**: Push branches to slaclab and stack PRs with gh stack
  ([#489](https://github.com/slaclab/sc_linac_physics/pull/489),
  [`0bf5e97`](https://github.com/slaclab/sc_linac_physics/commit/0bf5e979e8e2a4f19a147cd658c1fd58df79bd02))

- **claude**: Stacked PRs no longer need to be drafts
  ([#502](https://github.com/slaclab/sc_linac_physics/pull/502),
  [`30a642c`](https://github.com/slaclab/sc_linac_physics/commit/30a642c941e3f512d1be1b45db229cc35df24de2))

- **rf-commissioning**: Say what the bridge signals comment means in plain words
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

### Features

- **rf-commissioning**: Add PhaseRun, one step loop for every phase
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

- **rf-commissioning**: Add RunnerBridge, PhaseRun on a daemon thread
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

### Refactoring

- **rf-commissioning**: PhaseBase.run() runs through PhaseRun
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))

- **rf-commissioning**: Run piezo pre-RF through PhaseRun and RunnerBridge
  ([#426](https://github.com/slaclab/sc_linac_physics/pull/426),
  [`5de5e1d`](https://github.com/slaclab/sc_linac_physics/commit/5de5e1db01b9dddc36e354026cb43cb8bb59a274))


## v9.62.0 (2026-11-03)

### Bug Fixes

- **tuning**: Harden sc-hl-tuner-curves fit against resets and bad samples
  ([#478](https://github.com/slaclab/sc_linac_physics/pull/478),
  [`4fe822a`](https://github.com/slaclab/sc_linac_physics/commit/4fe822a7f098a708615609d6f97d6641a58b6588))

### Features

- **tuning**: Package HL tuner response curves
  ([#478](https://github.com/slaclab/sc_linac_physics/pull/478),
  [`4fe822a`](https://github.com/slaclab/sc_linac_physics/commit/4fe822a7f098a708615609d6f97d6641a58b6588))

- **tuning**: Package HL tuner response curves and add sc-hl-tuner-curves
  ([#478](https://github.com/slaclab/sc_linac_physics/pull/478),
  [`4fe822a`](https://github.com/slaclab/sc_linac_physics/commit/4fe822a7f098a708615609d6f97d6641a58b6588))

### Refactoring

- **tuning**: Drop sc-hl-tuner-curves, keep only the packaged curves
  ([#478](https://github.com/slaclab/sc_linac_physics/pull/478),
  [`4fe822a`](https://github.com/slaclab/sc_linac_physics/commit/4fe822a7f098a708615609d6f97d6641a58b6588))


## v9.61.0 (2026-11-03)

### Chores

- **ci**: Bump actions/setup-python ([#475](https://github.com/slaclab/sc_linac_physics/pull/475),
  [`fcf7490`](https://github.com/slaclab/sc_linac_physics/commit/fcf74902ecb22d1ca042820be49fb3fba8196cc8))

### Features

- **sim**: Serve rack FREQ_OFFSET and mark CHIRP:DF invalid outside the chirp window
  ([#476](https://github.com/slaclab/sc_linac_physics/pull/476),
  [`6ff7825`](https://github.com/slaclab/sc_linac_physics/commit/6ff7825eef361e49cb22a5eec0e8911372669f24))


## v9.60.0 (2026-10-29)

### Bug Fixes

- **sim**: Give a completed characterization an in-limit measurement
  ([#471](https://github.com/slaclab/sc_linac_physics/pull/471),
  [`ae56ded`](https://github.com/slaclab/sc_linac_physics/commit/ae56ded42f4e1508cf108816194347dff0c1617b))

### Features

- **sim**: Start each cavity at its production values
  ([#471](https://github.com/slaclab/sc_linac_physics/pull/471),
  [`ae56ded`](https://github.com/slaclab/sc_linac_physics/commit/ae56ded42f4e1508cf108816194347dff0c1617b))


## v9.59.3 (2026-10-29)

### Bug Fixes

- **quench**: Don't crash validate_quench on a fault buffer with no decay
  ([#473](https://github.com/slaclab/sc_linac_physics/pull/473),
  [`61784d6`](https://github.com/slaclab/sc_linac_physics/commit/61784d6f410bb8532630044bf65253a511ddcffa))

### Build System

- Drop MANIFEST.in excludes that never match
  ([#470](https://github.com/slaclab/sc_linac_physics/pull/470),
  [`746086d`](https://github.com/slaclab/sc_linac_physics/commit/746086d86c2e5957bcadd4bf1d17e3034610eea4))

### Continuous Integration

- Skip data-folder CSVs in the PR size count
  ([#472](https://github.com/slaclab/sc_linac_physics/pull/472),
  [`487e65c`](https://github.com/slaclab/sc_linac_physics/commit/487e65c0afad6b4c8a6a0f1ef153d89a2c2b41d8))


## v9.59.2 (2026-10-28)

### Refactoring

- **rf-commissioning**: Drop the retired-phase mapping
  ([#467](https://github.com/slaclab/sc_linac_physics/pull/467),
  [`ee31460`](https://github.com/slaclab/sc_linac_physics/commit/ee314602704ae33d9292e839edf082415c489bb9))

- **rf-commissioning**: Fold HIGH_POWER_RAMP into MP_PROCESSING
  ([#467](https://github.com/slaclab/sc_linac_physics/pull/467),
  [`ee31460`](https://github.com/slaclab/sc_linac_physics/commit/ee314602704ae33d9292e839edf082415c489bb9))


## v9.59.1 (2026-10-28)

### Bug Fixes

- **rf-commissioning**: Give dark phase readouts their own text colour
  ([#466](https://github.com/slaclab/sc_linac_physics/pull/466),
  [`00da465`](https://github.com/slaclab/sc_linac_physics/commit/00da465c59440a1e6c572fb9032b21058e99899a))

- **rf-commissioning**: Keep running stage cards and dialogs readable
  ([#466](https://github.com/slaclab/sc_linac_physics/pull/466),
  [`00da465`](https://github.com/slaclab/sc_linac_physics/commit/00da465c59440a1e6c572fb9032b21058e99899a))

- **rf-commissioning**: Paint phase displays dark when shown on their own
  ([#466](https://github.com/slaclab/sc_linac_physics/pull/466),
  [`00da465`](https://github.com/slaclab/sc_linac_physics/commit/00da465c59440a1e6c572fb9032b21058e99899a))

- **rf-commissioning**: Paint the empty tab strip BG_DEEP
  ([#466](https://github.com/slaclab/sc_linac_physics/pull/466),
  [`00da465`](https://github.com/slaclab/sc_linac_physics/commit/00da465c59440a1e6c572fb9032b21058e99899a))

### Testing

- **microphonics**: Freeze the clock in the progress-estimate test
  ([#465](https://github.com/slaclab/sc_linac_physics/pull/465),
  [`d526aa9`](https://github.com/slaclab/sc_linac_physics/commit/d526aa9d385fad1a65c2451ad0313dd64a725399))


## v9.59.0 (2026-10-28)

### Bug Fixes

- **rf-commissioning**: Confirm the detune gain push before recording it
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Keep a live detune gain on record when SAVE fails
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF controller handles DB failures, step mode and Abort
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Push the detune gain without waiting on the put; keep the record's wording
  exact ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Read RFTESTSTAT, the with-RF result PV the IOC serves
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Refuse a running with-RF test before setup; time the wait by the clock
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Reserve a PhaseRun before starting it; keep failed attempts in results
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Resume the with-RF wait after a read error; flag IOC assumptions
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Runner fails the phase on any step fault; bridge always finishes
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Say setup_rf raises on out-of-tolerance results
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Start the with-RF test without waiting on the put; note what a failed
  setup_rf left ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

### Documentation

- Say what these comments mean in plain words
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Cite PUSH_DFGAIN's links; DFGAIN_NEW is copied, not computed
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Cite SAVE_DFGAIN's links; narrow its CHECK to who reads DFGAIN_SAVE
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Drop the old-records note on PiezoWithRFTest
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Explain PUSH_DFGAIN and SAVE_DFGAIN links in plain words
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Point the SAVE_DFGAIN CHECK at CavityCharPhase._push_results, not closed
  #285 ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

### Features

- **rf-commissioning**: Add PhaseRun, one step loop for every phase
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Add RunnerBridge, PhaseRun on a daemon thread
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF asks before re-running a stale setup
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF controller on the shared step runner
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF phase, detune check, start and wait for the test
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF phase, read results and push the reviewed detune gain
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Piezo with RF phase, RF and piezo setup
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Record the with-RF test status; Warning is not passed
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

### Refactoring

- **rf-commissioning**: PhaseBase.run() runs through PhaseRun
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

### Testing

- **rf-commissioning**: Drop the old-record PiezoWithRFTest tests
  ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))

- **rf-commissioning**: Feed the full-run tests the extra RFTESTSTS read; check the run reached the
  test ([#451](https://github.com/slaclab/sc_linac_physics/pull/451),
  [`fd611f0`](https://github.com/slaclab/sc_linac_physics/commit/fd611f0068787e433778002455b7e886e167c605))


## v9.58.0 (2026-10-28)

### Bug Fixes

- **rf-commissioning**: Reserve a PhaseRun before starting it; keep failed attempts in results
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

- **rf-commissioning**: Runner fails the phase on any step fault; bridge always finishes
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

- **rf_commissioning**: Let frequency tuning run on H1/H2, flag its limits
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Let the SSA tab resolve H1 and H2 cryomodules
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Offer Re-push Slope only after a passing SSA calibration
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Resolve H1/H2 in every controller, refuse them in frequency tuning
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Run SSA and piezo tests on the record's cavity
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Run SSA and piezo tests on the record's cavity; support H1/H2
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

- **rf_commissioning**: Tie Re-push Slope to the cavity the calibration ran on
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))

### Documentation

- Say what these comments mean in plain words
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

### Features

- **rf-commissioning**: Add PhaseRun, one step loop for every phase
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

- **rf-commissioning**: Add RunnerBridge, PhaseRun on a daemon thread
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

- **rf-commissioning**: Shared step runner (PhaseRun + RunnerBridge)
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

### Refactoring

- **rf-commissioning**: Drop unused PhaseBase._handle_abort
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

- **rf-commissioning**: PhaseBase.run() runs through PhaseRun
  ([#417](https://github.com/slaclab/sc_linac_physics/pull/417),
  [`53de7b5`](https://github.com/slaclab/sc_linac_physics/commit/53de7b5d034008243aa01e8076feaecf56a7666c))

### Testing

- **rf_commissioning**: Pass cryomodule keys, not ints, in controller mocks
  ([#460](https://github.com/slaclab/sc_linac_physics/pull/460),
  [`835bd8a`](https://github.com/slaclab/sc_linac_physics/commit/835bd8a7da52f4d3cceedffc88ad507b7da5b1c7))


## v9.57.1 (2026-10-28)

### Bug Fixes

- **rf-commissioning**: Share one trigger pool so batch controllers can be freed
  ([#437](https://github.com/slaclab/sc_linac_physics/pull/437),
  [`7f5bc48`](https://github.com/slaclab/sc_linac_physics/commit/7f5bc48e3142073920e47e68c63fcbc133882612))

### Documentation

- Say what these comments mean in plain words
  ([#424](https://github.com/slaclab/sc_linac_physics/pull/424),
  [`b3e5c98`](https://github.com/slaclab/sc_linac_physics/commit/b3e5c981cce07f93bac6d346174472d71d47a0b4))

- Say what these comments mean in plain words
  ([#437](https://github.com/slaclab/sc_linac_physics/pull/437),
  [`7f5bc48`](https://github.com/slaclab/sc_linac_physics/commit/7f5bc48e3142073920e47e68c63fcbc133882612))

- **q0**: Cite MOPMB090 for the Q0 method in the explainer
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Explain the fits and comparison statistics in plain words
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Explainer for how the Q0 app works
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Fix the explainer where Copilot's #418 review found it wrong
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Keep the fit verdict before the paper's error estimate
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Update explainer for #406, #443 and #415
  ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

- **q0**: Wording fixes from review ([#418](https://github.com/slaclab/sc_linac_physics/pull/418),
  [`820c0fd`](https://github.com/slaclab/sc_linac_physics/commit/820c0fd3abcffb78f1c543847b34b2c6111cf277))

### Refactoring

- **rf-commissioning**: One versioned UPDATE helper; drop dead DB forwarders
  ([#424](https://github.com/slaclab/sc_linac_physics/pull/424),
  [`b3e5c98`](https://github.com/slaclab/sc_linac_physics/commit/b3e5c981cce07f93bac6d346174472d71d47a0b4))

- **rf-commissioning**: Remove UI code nothing calls
  ([#423](https://github.com/slaclab/sc_linac_physics/pull/423),
  [`e9fbc96`](https://github.com/slaclab/sc_linac_physics/commit/e9fbc96694b995441281bee1be9bcbf5fd32dcf0))


## v9.57.0 (2026-10-27)

### Bug Fixes

- **rf-commissioning**: Add new phase columns to existing database files
  ([#425](https://github.com/slaclab/sc_linac_physics/pull/425),
  [`d9a612b`](https://github.com/slaclab/sc_linac_physics/commit/d9a612be9b459f0652f0f4245a20697e48357ae1))

- **rf-commissioning**: Frequency tuning keeps a recent SSA cal, refuses while one runs
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

### Documentation

- Say what these comments mean in plain words
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- Say what these comments mean in plain words
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

- **rf-commissioning**: Say cavity char keeps a recent SSA calibration
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **rf-commissioning**: Say cavity char keeps a recent SSA calibration
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

### Features

- **rf-commissioning**: Ask before recalibrating an old SSA in cavity char
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **rf-commissioning**: Ask before recalibrating an old SSA in cavity char
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

- **rf-commissioning**: Cavity char calibrates the SSA and tunes before measuring
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **rf-commissioning**: Cavity char calibrates the SSA and tunes before measuring
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

- **rf-commissioning**: Cavity char panel runs the new setup steps
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **rf-commissioning**: Cavity char panel runs the new setup steps
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

- **rf-commissioning**: Frequency tuning calibrates the SSA before tuning
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **rf-commissioning**: SSA char turns RF off and zeroes rack DACs before calibrating
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

- **sc-linac**: Read the SSA calibration time from SSA:CALTS
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

- **sc-linac**: Read the SSA calibration time from SSA:CALTS
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))

### Refactoring

- **rf-commissioning**: Share the keep-or-rerun SSA cal decision
  ([#401](https://github.com/slaclab/sc_linac_physics/pull/401),
  [`e18a027`](https://github.com/slaclab/sc_linac_physics/commit/e18a0278dda19c61f44ab3b12202b0731465bf29))

### Testing

- **rf-commissioning**: Check DACs are zero when the SSA resets
  ([#402](https://github.com/slaclab/sc_linac_physics/pull/402),
  [`0ab18fe`](https://github.com/slaclab/sc_linac_physics/commit/0ab18feec4ebfab921981c80955774dd6fa9de8f))


## v9.56.3 (2026-10-23)

### Bug Fixes

- **rf_commissioning**: Offer Re-push Slope only after a passing SSA calibration
  ([#458](https://github.com/slaclab/sc_linac_physics/pull/458),
  [`93a2e15`](https://github.com/slaclab/sc_linac_physics/commit/93a2e15b6f4f1016992c1e00bd197a6b3898c8e7))

- **rf_commissioning**: Tie Re-push Slope to the cavity the calibration ran on
  ([#458](https://github.com/slaclab/sc_linac_physics/pull/458),
  [`93a2e15`](https://github.com/slaclab/sc_linac_physics/commit/93a2e15b6f4f1016992c1e00bd197a6b3898c8e7))


## v9.56.2 (2026-10-23)

### Bug Fixes

- **rf_commissioning**: Open the next phase's tab, label it "Up next", and highlight dropdown items
  ([#459](https://github.com/slaclab/sc_linac_physics/pull/459),
  [`c5f6382`](https://github.com/slaclab/sc_linac_physics/commit/c5f6382eac1eb139c1988c9cb27038a334b528df))

- **rf_commissioning**: Paint the header dropdown hover highlight
  ([#459](https://github.com/slaclab/sc_linac_physics/pull/459),
  [`c5f6382`](https://github.com/slaclab/sc_linac_physics/commit/c5f6382eac1eb139c1988c9cb27038a334b528df))


## v9.56.1 (2026-10-23)

### Bug Fixes

- **rf_commissioning**: A refused stage check leaves the tuning attempt open
  ([#456](https://github.com/slaclab/sc_linac_physics/pull/456),
  [`148f283`](https://github.com/slaclab/sc_linac_physics/commit/148f2835fa911551ccf30db86bc3adca91331036))

- **rf_commissioning**: Look up the frequency tuning attempt for the active record each stage
  ([#456](https://github.com/slaclab/sc_linac_physics/pull/456),
  [`148f283`](https://github.com/slaclab/sc_linac_physics/commit/148f2835fa911551ccf30db86bc3adca91331036))

- **rf_commissioning**: Mark Push to Cavity as required and a finished Stage 4 as re-run
  ([#457](https://github.com/slaclab/sc_linac_physics/pull/457),
  [`a469411`](https://github.com/slaclab/sc_linac_physics/commit/a469411d951731586a08574c6281e42dce9aad44))

- **rf_commissioning**: Retrying a failed frequency tuning stage can complete the phase
  ([#456](https://github.com/slaclab/sc_linac_physics/pull/456),
  [`148f283`](https://github.com/slaclab/sc_linac_physics/commit/148f2835fa911551ccf30db86bc3adca91331036))

### Documentation

- **tuning**: Added inline pointer to reference usage of 0.75
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Added steps_moved line to auto_tune block of code
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Added verb so that the sentence in Tolerances section can be read as a standalone
  sentence
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Addressing a few PR comments at a time and implementing suggestions
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Addressing comments from Lisa and implementing suggested fixes
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Addressing CoPilot comment to clarify detune units versus calculated microstep count
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Addressing CoPilot comment to clarify SELA tuning applies beyond the GUI
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Addressing CoPilot comment to distinguish runaway step-budget guard from DetuneError
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Adjusted Piezo tuner role description as a result of integrator question
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Capitalized Drive It header and clarified reference to fault column in section 6
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Changed variable to expeted_steps and spelled out 1.94 and 1.27 times reference to
  believed scale
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Changed wording regarding actuators splitting the work
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Claried language around commissioning stage refuses to tune until DF_COLD is pushed
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Fixed typo in Section 5
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Oops, noticed a typo
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Put parastic modes back in and flag CHECK for integral controller
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Specified name of table column reference in section 6
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))

- **tuning**: Updated tuner table with SELA settling to reflect no wait after RF on
  ([`e9726fd`](https://github.com/slaclab/sc_linac_physics/commit/e9726fd477c68224e25b9292c2837c519ba0c102))


## v9.56.0 (2026-10-22)

### Bug Fixes

- **watcher**: Only signal a pid file's process if it is the watcher
  ([#455](https://github.com/slaclab/sc_linac_physics/pull/455),
  [`6774cfa`](https://github.com/slaclab/sc_linac_physics/commit/6774cfa4342252751e22a029ea5bb3ce70803b3e))

- **watcher**: Wait for local watchers to stop, per-user state dir
  ([#455](https://github.com/slaclab/sc_linac_physics/pull/455),
  [`6774cfa`](https://github.com/slaclab/sc_linac_physics/commit/6774cfa4342252751e22a029ea5bb3ce70803b3e))

### Features

- **watcher**: Run watchers as local processes when tmux_launcher is missing
  ([#455](https://github.com/slaclab/sc_linac_physics/pull/455),
  [`6774cfa`](https://github.com/slaclab/sc_linac_physics/commit/6774cfa4342252751e22a029ea5bb3ce70803b3e))


## v9.55.1 (2026-10-22)

### Bug Fixes

- **rf_commissioning**: Piezo with RF re-reads RFTESTSTAT before push, clears old results at run
  start ([#453](https://github.com/slaclab/sc_linac_physics/pull/453),
  [`4f94c46`](https://github.com/slaclab/sc_linac_physics/commit/4f94c460f9cdaeb0f2081e42e5ce72b23f6f1955))


## v9.55.0 (2026-10-22)

### Bug Fixes

- **rf-commissioning**: Confirm the detune gain push before recording it
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Keep a live detune gain on record when SAVE fails
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Push the detune gain without waiting on the put; keep the record's wording
  exact ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Read RFTESTSTAT, the with-RF result PV the IOC serves
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Refuse a running with-RF test before setup; time the wait by the clock
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Resume the with-RF wait after a read error; flag IOC assumptions
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Say setup_rf raises on out-of-tolerance results
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Start the with-RF test without waiting on the put; note what a failed
  setup_rf left ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

### Documentation

- Say what these comments mean in plain words
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **auto-setup**: Explain why the setup reads the checkboxes first
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **auto-setup**: Name the variables _run uses instead of the checkboxes
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **auto-setup**: Reword the channel watcher docstring per review
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **displays**: Plain-words fetch, threading and q0 comments
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **displays**: Say what the fetch, threading and q0 comments mean in plain words
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **epics**: Add a page on reading an IOC record's fields and links
  ([#448](https://github.com/slaclab/sc_linac_physics/pull/448),
  [`fc14c8a`](https://github.com/slaclab/sc_linac_physics/commit/fc14c8a4103d7e8ce7505cd08a4206d3847ba100))

- **epics**: PP only processes Passive records; the push copies the current value; the put wait is
  bounded ([#448](https://github.com/slaclab/sc_linac_physics/pull/448),
  [`fc14c8a`](https://github.com/slaclab/sc_linac_physics/commit/fc14c8a4103d7e8ce7505cd08a4206d3847ba100))

- **field-emission**: Say why the timestamps column name matters
  ([#434](https://github.com/slaclab/sc_linac_physics/pull/434),
  [`388373d`](https://github.com/slaclab/sc_linac_physics/commit/388373de0c7780a3e328ad5614a21082b5830299))

- **rf-commissioning**: Cite PUSH_DFGAIN's links; DFGAIN_NEW is copied, not computed
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Cite SAVE_DFGAIN's links; narrow its CHECK to who reads DFGAIN_SAVE
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Drop the old-records note on PiezoWithRFTest
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Every stepper runs 256 microsteps per step
  ([#433](https://github.com/slaclab/sc_linac_physics/pull/433),
  [`00833a2`](https://github.com/slaclab/sc_linac_physics/commit/00833a2b3b7c908434b1aef5cca0370028b183b4))

- **rf-commissioning**: Explain PUSH_DFGAIN and SAVE_DFGAIN links in plain words
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Leave the trigger-pool comment to #437, which replaces it
  ([#433](https://github.com/slaclab/sc_linac_physics/pull/433),
  [`00833a2`](https://github.com/slaclab/sc_linac_physics/commit/00833a2b3b7c908434b1aef5cca0370028b183b4))

- **rf-commissioning**: Plain-words threading, push and conflict comments
  ([#433](https://github.com/slaclab/sc_linac_physics/pull/433),
  [`00833a2`](https://github.com/slaclab/sc_linac_physics/commit/00833a2b3b7c908434b1aef5cca0370028b183b4))

- **rf-commissioning**: Point the SAVE_DFGAIN CHECK at CavityCharPhase._push_results, not closed
  #285 ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Say MICROSTEPS_PER_STEP is a set count, not gearing
  ([#433](https://github.com/slaclab/sc_linac_physics/pull/433),
  [`00833a2`](https://github.com/slaclab/sc_linac_physics/commit/00833a2b3b7c908434b1aef5cca0370028b183b4))

- **rf-commissioning**: Say what the threading, push and conflict comments mean in plain words
  ([#433](https://github.com/slaclab/sc_linac_physics/pull/433),
  [`00833a2`](https://github.com/slaclab/sc_linac_physics/commit/00833a2b3b7c908434b1aef5cca0370028b183b4))

### Features

- **rf-commissioning**: Piezo with RF asks before re-running a stale setup
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Piezo with RF phase, detune check, start and wait for the test
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Piezo with RF phase, read results and push the reviewed detune gain
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Piezo with RF phase, RF and piezo setup
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Record the with-RF test status; Warning is not passed
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

### Refactoring

- **rf-commissioning**: Piezo with RF reads recency through LastSetupResult
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

### Testing

- **rf-commissioning**: Drop the old-record PiezoWithRFTest tests
  ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))

- **rf-commissioning**: Feed the full-run tests the extra RFTESTSTS read; check the run reached the
  test ([#450](https://github.com/slaclab/sc_linac_physics/pull/450),
  [`cdfc36c`](https://github.com/slaclab/sc_linac_physics/commit/cdfc36cc037974e95da1027cf7eab3cda2ea69f4))


## v9.54.0 (2026-10-21)

### Bug Fixes

- **cli**: Sc-pv-info reads record fields from the owning record
  ([#449](https://github.com/slaclab/sc_linac_physics/pull/449),
  [`7b96919`](https://github.com/slaclab/sc_linac_physics/commit/7b9691944ff619ed1c6262b15d6de11c75bbfb6c))

### Features

- **cli**: Add sc-pv-info, a read-only description of an EPICS record
  ([#449](https://github.com/slaclab/sc_linac_physics/pull/449),
  [`7b96919`](https://github.com/slaclab/sc_linac_physics/commit/7b9691944ff619ed1c6262b15d6de11c75bbfb6c))

- **cli**: Let sc-pv-info find cryo, decarad, vacuum and magnet suffixes
  ([#449](https://github.com/slaclab/sc_linac_physics/pull/449),
  [`7b96919`](https://github.com/slaclab/sc_linac_physics/commit/7b9691944ff619ed1c6262b15d6de11c75bbfb6c))


## v9.53.0 (2026-10-21)

### Bug Fixes

- **q0**: A failed cryo write no longer skips the rest of cleanup
  ([#406](https://github.com/slaclab/sc_linac_physics/pull/406),
  [`60ae1a4`](https://github.com/slaclab/sc_linac_physics/commit/60ae1a4539db3607039d668e4532194da3c083aa))

- **q0**: Read and write cryo PVs through PV, so failures are errors not None
  ([#406](https://github.com/slaclab/sc_linac_physics/pull/406),
  [`60ae1a4`](https://github.com/slaclab/sc_linac_physics/commit/60ae1a4539db3607039d668e4532194da3c083aa))

- **q0**: Restore the saved DS level target in shut_off too
  ([#406](https://github.com/slaclab/sc_linac_physics/pull/406),
  [`60ae1a4`](https://github.com/slaclab/sc_linac_physics/commit/60ae1a4539db3607039d668e4532194da3c083aa))

- **q0**: Restore the starting DS level target, leave SSAs on at shut_off
  ([#406](https://github.com/slaclab/sc_linac_physics/pull/406),
  [`60ae1a4`](https://github.com/slaclab/sc_linac_physics/commit/60ae1a4539db3607039d668e4532194da3c083aa))

### Documentation

- Say what these comments mean in plain words
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))

- **q0**: Full sentences in the _attempt_each docstring
  ([#406](https://github.com/slaclab/sc_linac_physics/pull/406),
  [`60ae1a4`](https://github.com/slaclab/sc_linac_physics/commit/60ae1a4539db3607039d668e4532194da3c083aa))

- **rf-commissioning**: Say cavity char keeps a recent SSA calibration
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))

### Features

- **rf-commissioning**: Ask before recalibrating an old SSA in cavity char
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))

- **rf-commissioning**: Cavity char calibrates the SSA and tunes before measuring
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))

- **rf-commissioning**: Cavity char panel runs the new setup steps
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))

- **sc-linac**: Read the SSA calibration time from SSA:CALTS
  ([#400](https://github.com/slaclab/sc_linac_physics/pull/400),
  [`7695773`](https://github.com/slaclab/sc_linac_physics/commit/7695773eeab12025685950f3d09d925e132eb27f))


## v9.52.0 (2026-10-21)

### Bug Fixes

- **archiver**: Chunk string PVs from their ncount totals
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Count every window before falling back to one request
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Fetch long windows in chunks sized by bytes
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **q0**: Report ValueError from calc_q0 through Q0Worker's error signal
  ([#443](https://github.com/slaclab/sc_linac_physics/pull/443),
  [`c1d7726`](https://github.com/slaclab/sc_linac_physics/commit/c1d77264ecc035d0e50a8606e9f683294c8be355))

- **q0**: Stop rewriting the data file when loading a Q0 measurement
  ([#415](https://github.com/slaclab/sc_linac_physics/pull/415),
  [`ebd2b1e`](https://github.com/slaclab/sc_linac_physics/commit/ebd2b1e938e676a1af353c49c01dabb820aa9471))

### Code Style

- **cli**: Wrap sc-edm module docstring under flake8's line limit
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

### Documentation

- **archiver**: Give the archiver client its own page
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Record that waveforms are not archived
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Say what the bad-reply comment means in plain words
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Say why the PV is wrapped in count_3600(...)
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **cli**: Point sc-edm module docstring at the docs page for examples
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

- **edm**: Record what the production test on lcls-srv01 showed
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

- **edm**: Say what SELCHAR selects on the cavity main screen
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

### Features

- **cli**: Add sc-edm to open SRF EDM screens from the terminal
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

- **edm**: Name the cavity screen tabs and add --char for sub-tabs
  ([#441](https://github.com/slaclab/sc_linac_physics/pull/441),
  [`80e93d9`](https://github.com/slaclab/sc_linac_physics/commit/80e93d9eab71ab7e1164b39261ff7a86ecf33a90))

### Performance Improvements

- **archiver**: Build each chunk's frame as it arrives
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

- **archiver**: Plan chunks from the archiver's own sample counts
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))

### Refactoring

- **archiver**: Expose the chunk loop as iter_range_chunks
  ([#376](https://github.com/slaclab/sc_linac_physics/pull/376),
  [`3a32b5f`](https://github.com/slaclab/sc_linac_physics/commit/3a32b5f722d9a22d148c755ddf8319a5eca00e6c))


## v9.51.0 (2026-10-21)

### Bug Fixes

- **rf-commissioning**: Confirm the detune gain push before recording it
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Keep a live detune gain on record when SAVE fails
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Push the detune gain without waiting on the put; keep the record's wording
  exact ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Read RFTESTSTAT, the with-RF result PV the IOC serves
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Refuse a running with-RF test before setup; time the wait by the clock
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Resume the with-RF wait after a read error; flag IOC assumptions
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Say setup_rf raises on out-of-tolerance results
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Start the with-RF test without waiting on the put; note what a failed
  setup_rf left ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

### Documentation

- Say what these comments mean in plain words
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Cite PUSH_DFGAIN's links; DFGAIN_NEW is copied, not computed
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Cite SAVE_DFGAIN's links; narrow its CHECK to who reads DFGAIN_SAVE
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Drop the old-records note on PiezoWithRFTest
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Explain PUSH_DFGAIN and SAVE_DFGAIN links in plain words
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Point the SAVE_DFGAIN CHECK at CavityCharPhase._push_results, not closed
  #285 ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **simulation**: Leave the SSA type comment to #438, which removes it
  ([#432](https://github.com/slaclab/sc_linac_physics/pull/432),
  [`e8f52e4`](https://github.com/slaclab/sc_linac_physics/commit/e8f52e44c18a6b6c87e6748578c1667b091a7339))

- **simulation**: Plain-words lock, putter and SSA type comments
  ([#432](https://github.com/slaclab/sc_linac_physics/pull/432),
  [`e8f52e4`](https://github.com/slaclab/sc_linac_physics/commit/e8f52e44c18a6b6c87e6748578c1667b091a7339))

- **simulation**: Say what the locks, putters and SSA type comments mean in plain words
  ([#432](https://github.com/slaclab/sc_linac_physics/pull/432),
  [`e8f52e4`](https://github.com/slaclab/sc_linac_physics/commit/e8f52e44c18a6b6c87e6748578c1667b091a7339))

- **simulation**: The nominal slope is only SCALE's fallback
  ([#432](https://github.com/slaclab/sc_linac_physics/pull/432),
  [`e8f52e4`](https://github.com/slaclab/sc_linac_physics/commit/e8f52e44c18a6b6c87e6748578c1667b091a7339))

- **utils**: Say what the archiver, put-retry and logger comments mean in plain words
  ([#431](https://github.com/slaclab/sc_linac_physics/pull/431),
  [`5589d7d`](https://github.com/slaclab/sc_linac_physics/commit/5589d7d092bb3a2a632c4a7ec2ba279c61eb407e))

### Features

- **rf-commissioning**: Piezo with RF phase, detune check, start and wait for the test
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Piezo with RF phase, read results and push the reviewed detune gain
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Piezo with RF phase, RF and piezo setup
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Piezo with RF phase, steps 7-9
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Record the with-RF test status; Warning is not passed
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

### Testing

- **rf-commissioning**: Drop the old-record PiezoWithRFTest tests
  ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))

- **rf-commissioning**: Feed the full-run tests the extra RFTESTSTS read; check the run reached the
  test ([#409](https://github.com/slaclab/sc_linac_physics/pull/409),
  [`0639cdd`](https://github.com/slaclab/sc_linac_physics/commit/0639cdd432553961af642c3a95f532312266ecec))


## v9.50.0 (2026-10-20)

### Bug Fixes

- **rf-commissioning**: Refuse a running with-RF test before setup; time the wait by the clock
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Resume the with-RF wait after a read error; flag IOC assumptions
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Say setup_rf raises on out-of-tolerance results
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Start the with-RF test without waiting on the put; note what a failed
  setup_rf left ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

### Documentation

- Say what these comments mean in plain words
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

### Features

- **rf-commissioning**: Piezo with RF phase, detune check, start and wait for the test
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Piezo with RF phase, RF and piezo setup
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Piezo with RF phase, steps 1-6
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))

- **rf-commissioning**: Skip SSA cal and characterization younger than an hour
  ([#408](https://github.com/slaclab/sc_linac_physics/pull/408),
  [`73636a8`](https://github.com/slaclab/sc_linac_physics/commit/73636a840b2c6aa3c37fcfb6162949f97148a348))


## v9.49.3 (2026-10-20)

### Refactoring

- **tuning**: Name the auto-tune undershoot factor
  ([#442](https://github.com/slaclab/sc_linac_physics/pull/442),
  [`b593b61`](https://github.com/slaclab/sc_linac_physics/commit/b593b61ca74154f7a323c8ecb80b90ff61c43829))


## v9.49.2 (2026-10-19)

### Bug Fixes

- **rf-commissioning**: Read RFTESTSTAT, the with-RF result PV the IOC serves
  ([#407](https://github.com/slaclab/sc_linac_physics/pull/407),
  [`7d7f095`](https://github.com/slaclab/sc_linac_physics/commit/7d7f09521c135a6e61d5efe931c109d5cdb76dc6))

- **ssa**: Check abort and time out while waiting on CALSTS
  ([#403](https://github.com/slaclab/sc_linac_physics/pull/403),
  [`3ed67dc`](https://github.com/slaclab/sc_linac_physics/commit/3ed67dc1fb70698a553f57b21e2c04a39e1177b7))

- **ssa**: Check abort on the completion poll and log the read CALSTS value
  ([#403](https://github.com/slaclab/sc_linac_physics/pull/403),
  [`3ed67dc`](https://github.com/slaclab/sc_linac_physics/commit/3ed67dc1fb70698a553f57b21e2c04a39e1177b7))

- **ssa**: Honor an abort that lands as SSA calibration finishes
  ([#403](https://github.com/slaclab/sc_linac_physics/pull/403),
  [`3ed67dc`](https://github.com/slaclab/sc_linac_physics/commit/3ed67dc1fb70698a553f57b21e2c04a39e1177b7))


## v9.49.1 (2026-10-19)

### Bug Fixes

- **rf-commissioning**: Piezo pre-RF no longer reads message PVs production lacks
  ([#397](https://github.com/slaclab/sc_linac_physics/pull/397),
  [`15e58dd`](https://github.com/slaclab/sc_linac_physics/commit/15e58dd1d5e02b278a64b67224470fc99b9bacd1))

- **rf-commissioning**: Piezo pre-RF reads the production TESTMSG1/2 PV names
  ([#397](https://github.com/slaclab/sc_linac_physics/pull/397),
  [`15e58dd`](https://github.com/slaclab/sc_linac_physics/commit/15e58dd1d5e02b278a64b67224470fc99b9bacd1))

- **rf-commissioning**: Read pre-RF messages from PZT:TESTMSG1/2
  ([#397](https://github.com/slaclab/sc_linac_physics/pull/397),
  [`15e58dd`](https://github.com/slaclab/sc_linac_physics/commit/15e58dd1d5e02b278a64b67224470fc99b9bacd1))

- **sim**: Piezo pre-RF channel states match production (Pass/Warning/Fail)
  ([#397](https://github.com/slaclab/sc_linac_physics/pull/397),
  [`15e58dd`](https://github.com/slaclab/sc_linac_physics/commit/15e58dd1d5e02b278a64b67224470fc99b9bacd1))


## v9.49.0 (2026-10-19)

### Documentation

- Say what these comments mean in plain words
  ([#438](https://github.com/slaclab/sc_linac_physics/pull/438),
  [`a1d82bf`](https://github.com/slaclab/sc_linac_physics/commit/a1d82bfd70899cfc6b231a5cb66d49bcc2c0ccde))

- **sc-linac**: HL PwrRating is 1 kW per cavity, not per pair
  ([#438](https://github.com/slaclab/sc_linac_physics/pull/438),
  [`a1d82bf`](https://github.com/slaclab/sc_linac_physics/commit/a1d82bfd70899cfc6b231a5cb66d49bcc2c0ccde))

### Features

- **sc-linac**: Read SSA rated power from SSA:PwrRating
  ([#438](https://github.com/slaclab/sc_linac_physics/pull/438),
  [`a1d82bf`](https://github.com/slaclab/sc_linac_physics/commit/a1d82bfd70899cfc6b231a5cb66d49bcc2c0ccde))


## v9.48.0 (2026-10-17)

### Bug Fixes

- **claude**: Bot exception needs plain text outside quotes
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Bot exception only for one bare gh api call
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Bot exception rejects backticks too
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Exempt only plain bot replies; one lookup, block on failure
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Parse the command like the shell before matching
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

### Chores

- **claude**: Also ask before close/reopen with a comment
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Ask before Claude posts PR comments or reviews
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

- **claude**: Ask on every pr/issue close or reopen
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

### Continuous Integration

- Fail hung tests after 60 s instead of the 6-hour job limit
  ([#436](https://github.com/slaclab/sc_linac_physics/pull/436),
  [`5f0c86f`](https://github.com/slaclab/sc_linac_physics/commit/5f0c86f367d7472674912161e50d72389a70f048))

### Documentation

- **claude-md**: Ask for whole sentences in comments, not shorthand
  ([#430](https://github.com/slaclab/sc_linac_physics/pull/430),
  [`4d645f7`](https://github.com/slaclab/sc_linac_physics/commit/4d645f75ab7c562344fab4ae1dd9f29f8cb1ca5b))

### Features

- **claude**: Let replies to bot review comments through without asking
  ([#439](https://github.com/slaclab/sc_linac_physics/pull/439),
  [`e73c06e`](https://github.com/slaclab/sc_linac_physics/commit/e73c06ec5e8b91e2e7a785167184d5d89f56ea7b))

### Testing

- **microphonics**: Stop progress timers the data acquisition tests leave running
  ([#435](https://github.com/slaclab/sc_linac_physics/pull/435),
  [`9cedddd`](https://github.com/slaclab/sc_linac_physics/commit/9ceddddd242351ddf15be6a4977c98abc837f27d))


## v9.47.4 (2026-10-16)

### Bug Fixes

- **sc-linac**: Abort the motor on a move timeout; don't retry a stuck SSA calibration
  ([#352](https://github.com/slaclab/sc_linac_physics/pull/352),
  [`848fd39`](https://github.com/slaclab/sc_linac_physics/commit/848fd39e36a0d9f0956872e260905978dcea9509))

- **sc-linac**: Time out the seven polling loops that could wait forever
  ([#352](https://github.com/slaclab/sc_linac_physics/pull/352),
  [`848fd39`](https://github.com/slaclab/sc_linac_physics/commit/848fd39e36a0d9f0956872e260905978dcea9509))

- **utils**: Small bugs in cavity, logger and the EPICS wrapper
  ([#352](https://github.com/slaclab/sc_linac_physics/pull/352),
  [`848fd39`](https://github.com/slaclab/sc_linac_physics/commit/848fd39e36a0d9f0956872e260905978dcea9509))

### Documentation

- **claude-md**: Import AGENTS.md instead of repeating the architecture
  ([#428](https://github.com/slaclab/sc_linac_physics/pull/428),
  [`c15bb4b`](https://github.com/slaclab/sc_linac_physics/commit/c15bb4b55f7d1bc50c013721f9de1ddecb9240c3))


## v9.47.3 (2026-10-15)

### Bug Fixes

- **epics**: Never re-send a put that already went out
  ([#349](https://github.com/slaclab/sc_linac_physics/pull/349),
  [`3f9eff9`](https://github.com/slaclab/sc_linac_physics/commit/3f9eff979ee438daea24f862e4898c1179cf35ab))


## v9.47.2 (2026-10-15)

### Bug Fixes

- **archiver**: Every failure is an ArchiverError; retry only gateway errors
  ([#393](https://github.com/slaclab/sc_linac_physics/pull/393),
  [`53aa2c4`](https://github.com/slaclab/sc_linac_physics/commit/53aa2c43a9b805a510e653190f252e363fa652e4))

### Chores

- **ci**: Bump actions/upload-artifact
  ([#410](https://github.com/slaclab/sc_linac_physics/pull/410),
  [`8d2a354`](https://github.com/slaclab/sc_linac_physics/commit/8d2a354cf26b65322f1320e0fc3a343f838c0afe))


## v9.47.1 (2026-10-15)

### Bug Fixes

- **sim**: Serve production types and enum states for SSA, rack, cryo and system PVs
  ([#399](https://github.com/slaclab/sc_linac_physics/pull/399),
  [`b8bb662`](https://github.com/slaclab/sc_linac_physics/commit/b8bb66242917db815cb4636cc7e3099096ea3319))


## v9.47.0 (2026-10-15)

### Bug Fixes

- **q0**: A failed cryo write no longer skips the rest of cleanup
  ([#396](https://github.com/slaclab/sc_linac_physics/pull/396),
  [`fd1832e`](https://github.com/slaclab/sc_linac_physics/commit/fd1832e476da721a5159efb12b149a8580a235de))

- **q0**: Read and write cryo PVs through PV, so failures are errors not None
  ([#396](https://github.com/slaclab/sc_linac_physics/pull/396),
  [`fd1832e`](https://github.com/slaclab/sc_linac_physics/commit/fd1832e476da721a5159efb12b149a8580a235de))

- **rf-commissioning**: Abort cavity char the way the phase now expects
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Address #395 review on cavity char targeting and saves
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Don't push a measurement after the record changes
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Drop the probe Q row from cavity char stored data
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Gate the cavity char push and vet the wait
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Honour dry_run in the three steps that ignored it
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Line up the cavity char panel's two columns
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Lock the toolbar and persist the cavity char run
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Make cavity char actually run and leave a trace
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Plainer cavity char confirm and one-decimal values
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Require PROBECALTS to advance past the pre-start value
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Reset the cavity char panel when the cavity changes
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Show this run's cavity char values in Stored Data
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Start Test must not push the measurement
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Stop pretending probe Q can be read back
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **sc-linac**: Check should_abort once more after the characterization settles
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

### Documentation

- **q0**: Full sentences in the _attempt_each docstring
  ([#396](https://github.com/slaclab/sc_linac_physics/pull/396),
  [`fd1832e`](https://github.com/slaclab/sc_linac_physics/commit/fd1832e476da721a5159efb12b149a8580a235de))

- **rf-commissioning**: Correct the spec's threading claim
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Design for the cavity characterization phase UI
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Drop the cavity char UI plan and spec from the repo
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Implementation plan for the cavity char UI
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Record that PROBECALTS is stamped at run start
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Record that push, not save, is what the hardware uses
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Resync the cavity char UI spec with the new CLAUDE.md
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

### Features

- **rf-commissioning**: Add the cavity characterization controller
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Add the cavity characterization UI builder
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Cavity characterization phase, steps 1-4
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Cavity characterization phase, steps 5-7
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Cavity characterization UI
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Implement the cavity characterization phase backend
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Live PV readouts on the cavity char panel
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Read and push probe Q; revalidate results before push
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Record cavity char tolerance; out of range is not passed
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Replace the cavity char placeholder display
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Review and push cavity char results
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **sc-linac**: Let callers abort Cavity.wait_for_characterization
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

### Refactoring

- **rf-commissioning**: Abort the characterization wait through abort_flag
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))

- **rf-commissioning**: Run cavity char through auto setup's code
  ([#395](https://github.com/slaclab/sc_linac_physics/pull/395),
  [`a8045e8`](https://github.com/slaclab/sc_linac_physics/commit/a8045e8cc3927c31a635d06c322686a8fc0ac0e7))


## v9.46.0 (2026-10-15)

### Bug Fixes

- **cavity-display**: Catch our PVInvalidError in EnumLabel
  ([#365](https://github.com/slaclab/sc_linac_physics/pull/365),
  [`46e8c65`](https://github.com/slaclab/sc_linac_physics/commit/46e8c653a22dca6c84b1a31c371fcb826ec86087))

- **epics**: PV.severity is never None and never stale
  ([#365](https://github.com/slaclab/sc_linac_physics/pull/365),
  [`46e8c65`](https://github.com/slaclab/sc_linac_physics/commit/46e8c653a22dca6c84b1a31c371fcb826ec86087))

- **epics**: Refresh severity after a reconnect and on unmonitored PVs
  ([#365](https://github.com/slaclab/sc_linac_physics/pull/365),
  [`46e8c65`](https://github.com/slaclab/sc_linac_physics/commit/46e8c653a22dca6c84b1a31c371fcb826ec86087))

- **plot**: Draw archived and live samples as steps
  ([#366](https://github.com/slaclab/sc_linac_physics/pull/366),
  [`b4f7b17`](https://github.com/slaclab/sc_linac_physics/commit/b4f7b1723b35e85d82b59774ba6ded0c24315a34))

- **plot**: Hold each sample until the next, not the reverse
  ([#366](https://github.com/slaclab/sc_linac_physics/pull/366),
  [`b4f7b17`](https://github.com/slaclab/sc_linac_physics/commit/b4f7b1723b35e85d82b59774ba6ded0c24315a34))

### Features

- **plot**: Default PYDM_ARCHIVER_URL to utils.archiver's archiver
  ([#366](https://github.com/slaclab/sc_linac_physics/pull/366),
  [`b4f7b17`](https://github.com/slaclab/sc_linac_physics/commit/b4f7b1723b35e85d82b59774ba6ded0c24315a34))

### Refactoring

- **plot**: Draw plots from a CurveSet; drop EmbeddableArchiverPlot
  ([#366](https://github.com/slaclab/sc_linac_physics/pull/366),
  [`b4f7b17`](https://github.com/slaclab/sc_linac_physics/commit/b4f7b1723b35e85d82b59774ba6ded0c24315a34))

### Testing

- **plot**: Check the linked ViewBox re-enables auto-range
  ([#366](https://github.com/slaclab/sc_linac_physics/pull/366),
  [`b4f7b17`](https://github.com/slaclab/sc_linac_physics/commit/b4f7b1723b35e85d82b59774ba6ded0c24315a34))


## v9.45.5 (2026-10-15)

### Bug Fixes

- **sc-linac**: Magnet CTRL command values match the real enum
  ([#391](https://github.com/slaclab/sc_linac_physics/pull/391),
  [`f99b406`](https://github.com/slaclab/sc_linac_physics/commit/f99b40649b1767f9323073f95d65ea03cbfbe5a8))

### Documentation

- **sc-linac**: Magnet CTRL enum checked on every linac; drop the CHECK
  ([#391](https://github.com/slaclab/sc_linac_physics/pull/391),
  [`f99b406`](https://github.com/slaclab/sc_linac_physics/commit/f99b40649b1767f9323073f95d65ea03cbfbe5a8))

- **sc-linac**: XCOR and YCOR CTRL enums match the QUAD's
  ([#391](https://github.com/slaclab/sc_linac_physics/pull/391),
  [`f99b406`](https://github.com/slaclab/sc_linac_physics/commit/f99b40649b1767f9323073f95d65ea03cbfbe5a8))


## v9.45.4 (2026-10-15)

### Bug Fixes

- **archiver**: Chunk string PVs from their ncount totals
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Count every window before falling back to one request
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Fetch long windows in chunks planned from sample counts
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Fetch long windows in chunks sized by bytes
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

### Documentation

- **archiver**: Give the archiver client its own page
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Record that waveforms are not archived
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Say why the PV is wrapped in count_3600(...)
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

### Performance Improvements

- **archiver**: Build each chunk's frame as it arrives
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))

- **archiver**: Plan chunks from the archiver's own sample counts
  ([#374](https://github.com/slaclab/sc_linac_physics/pull/374),
  [`2d342a3`](https://github.com/slaclab/sc_linac_physics/commit/2d342a35472c2f10f50d542c26b930624e338661))


## v9.45.3 (2026-10-15)

### Bug Fixes

- **sim**: Leave CHA/CHB_TESTSTAT to #397
  ([#398](https://github.com/slaclab/sc_linac_physics/pull/398),
  [`5f263de`](https://github.com/slaclab/sc_linac_physics/commit/5f263de1d80ede21593b0c7cd7ea5e6a9c0bd4ed))

- **sim**: Serve production types and enum states for cavity and tuner PVs
  ([#398](https://github.com/slaclab/sc_linac_physics/pull/398),
  [`5f263de`](https://github.com/slaclab/sc_linac_physics/commit/5f263de1d80ede21593b0c7cd7ea5e6a9c0bd4ed))


## v9.45.2 (2026-10-14)

### Bug Fixes

- **utils**: Small bugs in cavity, logger and the EPICS wrapper
  ([#360](https://github.com/slaclab/sc_linac_physics/pull/360),
  [`eb17670`](https://github.com/slaclab/sc_linac_physics/commit/eb17670a351b325b7a5b8d35483ea00ecbf73b10))

### Testing

- Use our make_mock_pv and EPICS constants, not lcls_tools'
  ([#360](https://github.com/slaclab/sc_linac_physics/pull/360),
  [`eb17670`](https://github.com/slaclab/sc_linac_physics/commit/eb17670a351b325b7a5b8d35483ea00ecbf73b10))

- **epics**: Make_mock_pv mocks with spec=PV
  ([#360](https://github.com/slaclab/sc_linac_physics/pull/360),
  [`eb17670`](https://github.com/slaclab/sc_linac_physics/commit/eb17670a351b325b7a5b8d35483ea00ecbf73b10))


## v9.45.1 (2026-10-14)

### Bug Fixes

- **sim**: A run is active until its monitor writes the result; STOP reaches running children
  ([#392](https://github.com/slaclab/sc_linac_physics/pull/392),
  [`24cd769`](https://github.com/slaclab/sc_linac_physics/commit/24cd7691362134cfcace603ce8f53eb827887af9))

- **sim**: Launcher stop actually stops, and a missing script reports Failed
  ([#392](https://github.com/slaclab/sc_linac_physics/pull/392),
  [`24cd769`](https://github.com/slaclab/sc_linac_physics/commit/24cd7691362134cfcace603ce8f53eb827887af9))

- **sim**: Stamp PROBECALTS when a characterization starts
  ([#394](https://github.com/slaclab/sc_linac_physics/pull/394),
  [`8b75e58`](https://github.com/slaclab/sc_linac_physics/commit/8b75e586cc9adc8571fa596214881cd63a47a4fe))


## v9.45.0 (2026-10-14)

### Bug Fixes

- **rf-commissioning**: Require PROBECALTS to advance past the pre-start value
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

- **sc-linac**: Check should_abort once more after the characterization settles
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

### Documentation

- **rf-commissioning**: Record that PROBECALTS is stamped at run start
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

### Features

- **rf-commissioning**: Cavity characterization phase, steps 1-4
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

- **rf-commissioning**: Cavity characterization phase, steps 5-7
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

- **rf-commissioning**: Read and push probe Q; revalidate results before push
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

- **rf-commissioning**: Record cavity char tolerance; out of range is not passed
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

- **sc-linac**: Let callers abort Cavity.wait_for_characterization
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))

### Refactoring

- **rf-commissioning**: Abort the characterization wait through abort_flag
  ([#372](https://github.com/slaclab/sc_linac_physics/pull/372),
  [`2410e9d`](https://github.com/slaclab/sc_linac_physics/commit/2410e9d15f18d24bd540098e005255e41b2eb935))


## v9.44.1 (2026-10-14)

### Bug Fixes

- **stepper**: A failed write in abort cleanup can't skip the RF-off or VELO
  ([#355](https://github.com/slaclab/sc_linac_physics/pull/355),
  [`5750c2f`](https://github.com/slaclab/sc_linac_physics/commit/5750c2f99bd89e9f9e2097182cc55be6d7e8ede5))

- **stepper**: Stop the motor and restore limits when a move fails
  ([#355](https://github.com/slaclab/sc_linac_physics/pull/355),
  [`5750c2f`](https://github.com/slaclab/sc_linac_physics/commit/5750c2f99bd89e9f9e2097182cc55be6d7e8ede5))

### Documentation

- **stepper**: Record why stepper and cavity aborts stay separate
  ([#355](https://github.com/slaclab/sc_linac_physics/pull/355),
  [`5750c2f`](https://github.com/slaclab/sc_linac_physics/commit/5750c2f99bd89e9f9e2097182cc55be6d7e8ede5))

### Testing

- **stepper**: Abort when MOTOR_MOVING can't be read after a failed move
  ([#355](https://github.com/slaclab/sc_linac_physics/pull/355),
  [`5750c2f`](https://github.com/slaclab/sc_linac_physics/commit/5750c2f99bd89e9f9e2097182cc55be6d7e8ede5))


## v9.44.0 (2026-10-14)

### Bug Fixes

- **rf-commissioning**: Require PROBECALTS to advance past the pre-start value
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))

- **sc-linac**: Check should_abort once more after the characterization settles
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))

### Documentation

- **rf-commissioning**: Record that PROBECALTS is stamped at run start
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))

### Features

- **rf-commissioning**: Cavity characterization phase, steps 1-4
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))

- **sc-linac**: Let callers abort Cavity.wait_for_characterization
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))

### Refactoring

- **rf-commissioning**: Abort the characterization wait through abort_flag
  ([#371](https://github.com/slaclab/sc_linac_physics/pull/371),
  [`f41eccb`](https://github.com/slaclab/sc_linac_physics/commit/f41eccb4a251e9e56204282b049af9eca4e8feae))


## v9.43.0 (2026-10-14)

### Bug Fixes

- **sc-linac**: Check abort before accepting a settled characterization
  ([#369](https://github.com/slaclab/sc_linac_physics/pull/369),
  [`de851fb`](https://github.com/slaclab/sc_linac_physics/commit/de851fbd52f7fe69cacf5895d26fbcde6b071e2a))

- **sc-linac**: Check should_abort once more after the characterization settles
  ([#369](https://github.com/slaclab/sc_linac_physics/pull/369),
  [`de851fb`](https://github.com/slaclab/sc_linac_physics/commit/de851fbd52f7fe69cacf5895d26fbcde6b071e2a))

### Features

- **sc-linac**: Let callers abort Cavity.wait_for_characterization
  ([#369](https://github.com/slaclab/sc_linac_physics/pull/369),
  [`de851fb`](https://github.com/slaclab/sc_linac_physics/commit/de851fbd52f7fe69cacf5895d26fbcde6b071e2a))


## v9.42.4 (2026-10-13)

### Bug Fixes

- **sim**: L4B SSAs report the 7 kW type; coverage walk includes *_pvs lists
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

- **sim**: Serve magnet CTRL, STATE and INTLKSUMY as the real enums
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

- **sim**: Serve PULSE_STATUS as the real 5-state enum
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

- **sim**: Serve the cryo and vacuum PVs the model names; HL cryo prefixes match the model
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

- **sim**: Serve the magnet PVs the model names
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

### Documentation

- **sim**: 2 K is the operating temperature; drop the DS pressure CHECK
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))

### Testing

- **sim**: Check sc-sim serves every PV the hardware model names; add the cavity and SSA ones
  ([#390](https://github.com/slaclab/sc_linac_physics/pull/390),
  [`ab7582b`](https://github.com/slaclab/sc_linac_physics/commit/ab7582bd9789e4c5c1afc96d542d01bc6c5f3155))


## v9.42.3 (2026-10-13)

### Bug Fixes

- **sim**: L4B SSAs report the 7 kW type; coverage walk includes *_pvs lists
  ([#389](https://github.com/slaclab/sc_linac_physics/pull/389),
  [`157e07b`](https://github.com/slaclab/sc_linac_physics/commit/157e07bdc7f3c10f68a17107cf07e7bdcc74149e))

- **sim**: Serve magnet CTRL, STATE and INTLKSUMY as the real enums
  ([#389](https://github.com/slaclab/sc_linac_physics/pull/389),
  [`157e07b`](https://github.com/slaclab/sc_linac_physics/commit/157e07bdc7f3c10f68a17107cf07e7bdcc74149e))

- **sim**: Serve PULSE_STATUS as the real 5-state enum
  ([#389](https://github.com/slaclab/sc_linac_physics/pull/389),
  [`157e07b`](https://github.com/slaclab/sc_linac_physics/commit/157e07bdc7f3c10f68a17107cf07e7bdcc74149e))

- **sim**: Serve the magnet PVs the model names
  ([#389](https://github.com/slaclab/sc_linac_physics/pull/389),
  [`157e07b`](https://github.com/slaclab/sc_linac_physics/commit/157e07bdc7f3c10f68a17107cf07e7bdcc74149e))

### Testing

- **sim**: Check sc-sim serves every PV the hardware model names; add the cavity and SSA ones
  ([#389](https://github.com/slaclab/sc_linac_physics/pull/389),
  [`157e07b`](https://github.com/slaclab/sc_linac_physics/commit/157e07bdc7f3c10f68a17107cf07e7bdcc74149e))


## v9.42.2 (2026-10-13)

### Bug Fixes

- **sim**: L4B SSAs report the 7 kW type; coverage walk includes *_pvs lists
  ([#388](https://github.com/slaclab/sc_linac_physics/pull/388),
  [`f420b84`](https://github.com/slaclab/sc_linac_physics/commit/f420b846a261d9e333a74d22a3cd4817eaf24f45))

- **sim**: Serve PULSE_STATUS as the real 5-state enum
  ([#388](https://github.com/slaclab/sc_linac_physics/pull/388),
  [`f420b84`](https://github.com/slaclab/sc_linac_physics/commit/f420b846a261d9e333a74d22a3cd4817eaf24f45))

### Testing

- **sim**: Check sc-sim serves every PV the hardware model names; add the cavity and SSA ones
  ([#388](https://github.com/slaclab/sc_linac_physics/pull/388),
  [`f420b84`](https://github.com/slaclab/sc_linac_physics/commit/f420b846a261d9e333a74d22a3cd4817eaf24f45))


## v9.42.1 (2026-10-13)

### Bug Fixes

- **sim**: Lock the SSA calibration and stepper move start checks
  ([#387](https://github.com/slaclab/sc_linac_physics/pull/387),
  [`607a459`](https://github.com/slaclab/sc_linac_physics/commit/607a459f24541e8289b8414c2a45f19efe2b97d6))

- **sim**: SSA calibration and stepper moves run as tasks; INTLK_RESET_ALL resets
  ([#387](https://github.com/slaclab/sc_linac_physics/pull/387),
  [`607a459`](https://github.com/slaclab/sc_linac_physics/commit/607a459f24541e8289b8414c2a45f19efe2b97d6))


## v9.42.0 (2026-10-13)

### Features

- **rf-commissioning**: Record cavity char tolerance; out of range is not passed
  ([#370](https://github.com/slaclab/sc_linac_physics/pull/370),
  [`3882cc4`](https://github.com/slaclab/sc_linac_physics/commit/3882cc425dd8c795865df1a8d56c8f34a37e47e2))

### Performance Improvements

- **field-emission**: Fetch each run through the in-repo archiver client
  ([#328](https://github.com/slaclab/sc_linac_physics/pull/328),
  [`6f4b026`](https://github.com/slaclab/sc_linac_physics/commit/6f4b026bfd80108b208d17978a036c46fe585719))


## v9.41.8 (2026-10-13)

### Bug Fixes

- **utils**: Small bugs in cavity, logger and the EPICS wrapper
  ([#350](https://github.com/slaclab/sc_linac_physics/pull/350),
  [`93a824e`](https://github.com/slaclab/sc_linac_physics/commit/93a824ec58c9583caf27f9710b1b2fabcff08328))

### Continuous Integration

- Install HDF5 headers for the experimental Python test leg
  ([#373](https://github.com/slaclab/sc_linac_physics/pull/373),
  [`61923ac`](https://github.com/slaclab/sc_linac_physics/commit/61923acaeba2aeb350e0c9f3afe5bf62b10196c4))

- Pass HDF5 packages to the release workflow's experimental leg
  ([#373](https://github.com/slaclab/sc_linac_physics/pull/373),
  [`61923ac`](https://github.com/slaclab/sc_linac_physics/commit/61923acaeba2aeb350e0c9f3afe5bf62b10196c4))

### Documentation

- **tuning**: Define SELA, the step budget and truncation in the auto-tune explainer
  ([#357](https://github.com/slaclab/sc_linac_physics/pull/357),
  [`da43bda`](https://github.com/slaclab/sc_linac_physics/commit/da43bda6fa015cf6ac0c5945b26ef10a3723cdc5))

- **tuning**: Define SELA, the step budget and truncation in the auto-tune explainer
  ([#357](https://github.com/slaclab/sc_linac_physics/pull/357),
  [`73e0e0d`](https://github.com/slaclab/sc_linac_physics/commit/73e0e0dfbda52c5a680fd01d86465477e6b5938d))

### Testing

- **heatmap**: Make refetch-waits-for-abort test deterministic
  ([#375](https://github.com/slaclab/sc_linac_physics/pull/375),
  [`1705dbc`](https://github.com/slaclab/sc_linac_physics/commit/1705dbc9653cb9112464fecaebd2ed46f350df64))


## v9.41.7 (2026-10-12)

### Bug Fixes

- **cavity-display**: Run heatmap fetches on daemon threads
  ([#332](https://github.com/slaclab/sc_linac_physics/pull/332),
  [`b7b2d49`](https://github.com/slaclab/sc_linac_physics/commit/b7b2d498df326fa94e9561f5dd8288da7ebc6285))

- **cavity-display**: Share archiver slots across heatmap fetches
  ([#332](https://github.com/slaclab/sc_linac_physics/pull/332),
  [`b7b2d49`](https://github.com/slaclab/sc_linac_physics/commit/b7b2d498df326fa94e9561f5dd8288da7ebc6285))

- **tuning**: Lower auto-tune undershoot from 0.9 to 0.75
  ([#346](https://github.com/slaclab/sc_linac_physics/pull/346),
  [`29e9603`](https://github.com/slaclab/sc_linac_physics/commit/29e9603d64873d4fd9da9439a6dd54eeacb53463))

### Documentation

- **cavity-display**: Say what the repeated November hour is
  ([#332](https://github.com/slaclab/sc_linac_physics/pull/332),
  [`b7b2d49`](https://github.com/slaclab/sc_linac_physics/commit/b7b2d498df326fa94e9561f5dd8288da7ebc6285))

- **tuning**: Mark tuner SCALE error report as CHECK
  ([#346](https://github.com/slaclab/sc_linac_physics/pull/346),
  [`29e9603`](https://github.com/slaclab/sc_linac_physics/commit/29e9603d64873d4fd9da9439a6dd54eeacb53463))

- **tuning**: Record why auto-tune undershoot is 0.75
  ([#346](https://github.com/slaclab/sc_linac_physics/pull/346),
  [`29e9603`](https://github.com/slaclab/sc_linac_physics/commit/29e9603d64873d4fd9da9439a6dd54eeacb53463))

### Refactoring

- **cavity-display**: Read fault history through the in-repo archiver client
  ([#332](https://github.com/slaclab/sc_linac_physics/pull/332),
  [`b7b2d49`](https://github.com/slaclab/sc_linac_physics/commit/b7b2d498df326fa94e9561f5dd8288da7ebc6285))

- **cavity-display**: Remove unused archiver fault functions
  ([#332](https://github.com/slaclab/sc_linac_physics/pull/332),
  [`b7b2d49`](https://github.com/slaclab/sc_linac_physics/commit/b7b2d498df326fa94e9561f5dd8288da7ebc6285))


## v9.41.6 (2026-10-09)

### Bug Fixes

- **cavity-display**: Catch our PVInvalidError in EnumLabel
  ([#358](https://github.com/slaclab/sc_linac_physics/pull/358),
  [`c59ba31`](https://github.com/slaclab/sc_linac_physics/commit/c59ba31b9fcf1ac292c76a464b0cb4a2056da231))

### Documentation

- **claude-md**: Stacked PRs stay drafts until what they build on merges
  ([#353](https://github.com/slaclab/sc_linac_physics/pull/353),
  [`7921eed`](https://github.com/slaclab/sc_linac_physics/commit/7921eede5b369c3c645bd1cb8da9dda768bde83c))

- **claude-md**: Write for every audience, not two named reviewers
  ([#354](https://github.com/slaclab/sc_linac_physics/pull/354),
  [`8b16a88`](https://github.com/slaclab/sc_linac_physics/commit/8b16a88ca009bc5bbf776ca0d76a271c51bbc41a))

### Testing

- Drop local qapp fixtures that shadow pytest-qt's
  ([#351](https://github.com/slaclab/sc_linac_physics/pull/351),
  [`9f86e4e`](https://github.com/slaclab/sc_linac_physics/commit/9f86e4eec0c2851a80f5872fd275b5d368e456ad))

- Use our make_mock_pv and EPICS constants, not lcls_tools'
  ([#359](https://github.com/slaclab/sc_linac_physics/pull/359),
  [`f7f83a3`](https://github.com/slaclab/sc_linac_physics/commit/f7f83a3af617f22f15e9c519ede38a0aa51940fb))

- **conftest**: Install fake epics at import so sub-conftests can't load real epics first
  ([#361](https://github.com/slaclab/sc_linac_physics/pull/361),
  [`784e08c`](https://github.com/slaclab/sc_linac_physics/commit/784e08c3feb04fe5747193ae627abc60c1059ac9))


## v9.41.5 (2026-10-08)

### Bug Fixes

- **cavity-display**: Fetch fault counts off the Qt main thread
  ([#325](https://github.com/slaclab/sc_linac_physics/pull/325),
  [`488e0bc`](https://github.com/slaclab/sc_linac_physics/commit/488e0bc1e688ddfc916aa12653aea6ce21fc7501))

- **cavity-display**: Fetch fault counts on a daemon thread
  ([#325](https://github.com/slaclab/sc_linac_physics/pull/325),
  [`488e0bc`](https://github.com/slaclab/sc_linac_physics/commit/488e0bc1e688ddfc916aa12653aea6ce21fc7501))

- **cavity-display**: Hide a fault without refetching
  ([#325](https://github.com/slaclab/sc_linac_physics/pull/325),
  [`488e0bc`](https://github.com/slaclab/sc_linac_physics/commit/488e0bc1e688ddfc916aa12653aea6ce21fc7501))

- **cavity-display**: Show when fault counts are loading
  ([#325](https://github.com/slaclab/sc_linac_physics/pull/325),
  [`488e0bc`](https://github.com/slaclab/sc_linac_physics/commit/488e0bc1e688ddfc916aa12653aea6ce21fc7501))

### Refactoring

- **cavity-display**: Remove unused archiver fault functions
  ([#330](https://github.com/slaclab/sc_linac_physics/pull/330),
  [`02e0a34`](https://github.com/slaclab/sc_linac_physics/commit/02e0a34f19751e1b381a3261468681d19f19cc04))


## v9.41.4 (2026-10-08)

### Bug Fixes

- **explainers**: Redraw widgets when the site theme changes
  ([#345](https://github.com/slaclab/sc_linac_physics/pull/345),
  [`0d87aed`](https://github.com/slaclab/sc_linac_physics/commit/0d87aeddec9c27682644473a05a97ac75d25ad85))

### Continuous Integration

- **explainers**: Link the rendered view of markdown explainers in the preview comment
  ([#344](https://github.com/slaclab/sc_linac_physics/pull/344),
  [`b78774a`](https://github.com/slaclab/sc_linac_physics/commit/b78774a7932c44a7c45c6aa0599e076bffe6d19c))

### Documentation

- **tuning**: Turn the auto-tune explainer into a docs page with an inline simulator
  ([#345](https://github.com/slaclab/sc_linac_physics/pull/345),
  [`0d87aed`](https://github.com/slaclab/sc_linac_physics/commit/0d87aeddec9c27682644473a05a97ac75d25ad85))


## v9.41.3 (2026-10-07)

### Bug Fixes

- **explainers**: Embed only same-origin, single-link widget paragraphs; darken light-theme edges
  ([#343](https://github.com/slaclab/sc_linac_physics/pull/343),
  [`273e784`](https://github.com/slaclab/sc_linac_physics/commit/273e7849a61a5f8732a90e237633bd94b25f6f93))

### Continuous Integration

- **explainers**: Post preview links for widgets too
  ([#342](https://github.com/slaclab/sc_linac_physics/pull/342),
  [`5bf3a5e`](https://github.com/slaclab/sc_linac_physics/commit/5bf3a5e1115b3511b37c280c41e82617bae41052))

### Documentation

- Give explainers their own column, nav section and back-links
  ([#340](https://github.com/slaclab/sc_linac_physics/pull/340),
  [`1d5798c`](https://github.com/slaclab/sc_linac_physics/commit/1d5798c3907e560ee488b6655dfc926da8aee3ff))

- **claude-md**: Explainers are markdown pages with inline widgets
  ([#343](https://github.com/slaclab/sc_linac_physics/pull/343),
  [`273e784`](https://github.com/slaclab/sc_linac_physics/commit/273e7849a61a5f8732a90e237633bd94b25f6f93))

- **claude-md**: Let an explainer cover a piece several apps share
  ([#337](https://github.com/slaclab/sc_linac_physics/pull/337),
  [`c95f027`](https://github.com/slaclab/sc_linac_physics/commit/c95f027e7a864e300a68dd118617effd7b59f234))

- **explainers**: Record the explainer-vs-docs-page rule; check every explainer offline
  ([#337](https://github.com/slaclab/sc_linac_physics/pull/337),
  [`c95f027`](https://github.com/slaclab/sc_linac_physics/commit/c95f027e7a864e300a68dd118617effd7b59f234))

- **explainers**: Show widgets inline on explainer pages
  ([#343](https://github.com/slaclab/sc_linac_physics/pull/343),
  [`273e784`](https://github.com/slaclab/sc_linac_physics/commit/273e7849a61a5f8732a90e237633bd94b25f6f93))


## v9.41.2 (2026-10-07)

### Bug Fixes

- **tests**: Match log paths by directory and suffix, not substring
  ([#339](https://github.com/slaclab/sc_linac_physics/pull/339),
  [`ac2cba5`](https://github.com/slaclab/sc_linac_physics/commit/ac2cba59601e5a4a0fe266606f1b610050eb441a))


## v9.41.1 (2026-10-07)

### Bug Fixes

- **archiver**: Run parallel fetches on daemon threads
  ([#334](https://github.com/slaclab/sc_linac_physics/pull/334),
  [`2c17a0c`](https://github.com/slaclab/sc_linac_physics/commit/2c17a0c24565ead793d50eaa610a29b5b8bea272))

### Chores

- **codeowners**: Add Derikka as a cavity display owner
  ([#331](https://github.com/slaclab/sc_linac_physics/pull/331),
  [`27a89c5`](https://github.com/slaclab/sc_linac_physics/commit/27a89c51ab2bd4eeaa5d3f91edbf9efcdd0dfedf))

- **codeowners**: Add Sebastian and Ryan as field emission owners
  ([#329](https://github.com/slaclab/sc_linac_physics/pull/329),
  [`57e7452`](https://github.com/slaclab/sc_linac_physics/commit/57e7452cfcad1f099196e94b5ab9f92cde42a9fc))


## v9.41.0 (2026-10-07)

### Bug Fixes

- **archiver**: Address review comments
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Keep exact microseconds in sample timestamps
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Keep PST on samples from the fall-back hour
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

### Documentation

- **archiver**: Add a time-axis plot and use a run with real field emission
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Channel-to-cavity mapping depends on the decarad setup
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Cite why getDataForPVs is slower
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Move decarad setup out of the archiver docs
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Show the plots in the examples
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: The sample before start is not guaranteed
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **claude-md**: Daemon thread, not an executor, for calls that can hang
  ([#327](https://github.com/slaclab/sc_linac_physics/pull/327),
  [`728fe50`](https://github.com/slaclab/sc_linac_physics/commit/728fe50621dbea7d421acbb93fe55874edeb7202))

- **claude-md**: Point archiver reads at utils/archiver.py
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **claude-md**: Use an executor and a signal for background work, not QThread
  ([#327](https://github.com/slaclab/sc_linac_physics/pull/327),
  [`728fe50`](https://github.com/slaclab/sc_linac_physics/commit/728fe50621dbea7d421acbb93fe55874edeb7202))

### Features

- **archiver**: Add an archiver client to replace lcls_tools'
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

- **archiver**: Add get_series, pair_by_time and plot_over_time
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))

### Performance Improvements

- **archiver**: Tune timeouts and retries from on-site measurements
  ([#324](https://github.com/slaclab/sc_linac_physics/pull/324),
  [`28105a1`](https://github.com/slaclab/sc_linac_physics/commit/28105a1805470b850141445b00faebdd0b965ada))


## v9.40.0 (2026-10-06)

### Continuous Integration

- Recompute PR size in the commenting workflow instead of trusting the artifact
  ([#320](https://github.com/slaclab/sc_linac_physics/pull/320),
  [`9b5c32e`](https://github.com/slaclab/sc_linac_physics/commit/9b5c32e31c7e5acfded2f725f85588d583685298))

- Report PR size unavailable past the 3,000-file API cap; avoid SIGPIPE in top-files table
  ([#320](https://github.com/slaclab/sc_linac_physics/pull/320),
  [`9b5c32e`](https://github.com/slaclab/sc_linac_physics/commit/9b5c32e31c7e5acfded2f725f85588d583685298))

### Documentation

- **sc-linac**: HL SSA rating is per cavity
  ([#317](https://github.com/slaclab/sc_linac_physics/pull/317),
  [`eb2f781`](https://github.com/slaclab/sc_linac_physics/commit/eb2f7818f1c557c140aec3a97f65856f88af3778))

### Features

- **sc-linac**: Read SSA rated power from SSA:Type
  ([#317](https://github.com/slaclab/sc_linac_physics/pull/317),
  [`eb2f781`](https://github.com/slaclab/sc_linac_physics/commit/eb2f7818f1c557c140aec3a97f65856f88af3778))

- **sc-linac**: Record each cavity's SSA rated power
  ([#317](https://github.com/slaclab/sc_linac_physics/pull/317),
  [`eb2f781`](https://github.com/slaclab/sc_linac_physics/commit/eb2f7818f1c557c140aec3a97f65856f88af3778))


## v9.39.0 (2026-10-05)

### Bug Fixes

- **field-emission**: Caught and omitted corrupted date from h5
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Forgot to undo debug lines
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Guarding against empty measurement if using extended selection
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Moved cavity attribute to appopriate level
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Chores

- **field-emission**: Added new constant
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Added space for linting (killing multi-line comments seems to have worked)
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to clean up
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to clean up part II
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to clean up part IV
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to clean up part V?
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to fix linting
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to shorten project length
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Attempt to shorten script
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Cleaning up comments that i maybe shouldn't have written idk
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Describing new method in comment
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Discarding unused variable
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Fix linting error
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Fix so medadata can match to harmonic linearizers
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Fixing comment to match app -_-
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Guarding against reading empty cryomodule data
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Locking canvas minimum size
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Readded overwritten logic
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Remove unused constant
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Removing .csv file as is no longer necessary
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Removing antiquated scripts
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Removing comments
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Renamed file as csv is no longer used
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Renaming constant for specificity
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Reordering toggle button title to match plot x-y orientation
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Replaced variable with constant name
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Skip fitting when less than two samples are available instead of if any are
  available ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Splitting display into read and write versions; adding readme
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating docstrings
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating error as tuple for exception
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating if not cavity scenario
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating import statements
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating import statements in gui scripts
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Code Style

- **field-emission**: Breaking out constants
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Moving static method out of display class
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Moving static plot methods out of gui script and into plotting script
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Documentation

- **field-emission**: Added note on launcher entry point
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Adding entry point to readme
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating readme.md
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Features

- **field-emission**: Adding updater script to coordinate addition of future cryomodules
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Button and dialogues for cryomodule data addition (sandbox becomes production)
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Gui to display field emission data for characterization purposes
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Gui to display field emission data for characte…
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Message box for incorrect entries
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Workshopping ability to update gui -> less scripts, will refactor. she's
  getting big ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Refactoring

- **field-emission**: Added to field emission to cli launchers maybe
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Change file handling in conversion script; made file_handling method more
  reusable ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Claude fix need more love
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Completed method comments; modified file handling for portability
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Created file handling method to modularize across scripts
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Guarding in case of empty measurement set
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Implementing claude proposed index fix
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Inverting method logic and input/output
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Minimizing accidental global variable
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Modularized build_amplitude_pvs method across scripts
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Moving plot configuration into its own method
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Multi-date plot logic added
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Refactored gui into methods to make room for multi-date selection option
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Replace h5 conversion script with more portable version, removed old script
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Swapped zipped cryomodule CMAP for DICT
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating import statements
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating main gui script
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating to handle datasets that don't have columns named numerically. also
  using masked values because whatever I did before was not that lol
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating to use filtered radiation columns
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Using constants ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Using constants added h5 group paths to constants
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Using constants and eliminated dependency on csv
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Using constants, edited variable names in constants
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

### Testing

- **field-emission**: ACTUALLY adding test for measurements.py because that's not what happened in
  the last commit ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Adding test folder
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Adding tests for measurements.py. this might be physical pain
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Adding tests for plot_me.py
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Rearranging tests to match new method placement
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Revamping tests with claude additions because it's better at this (and more
  comprehensive) than I am ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field-emission**: Updating radio button check
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))

- **field_emission**: Had Claude update unit tests due to much refactoring
  ([#278](https://github.com/slaclab/sc_linac_physics/pull/278),
  [`0a41739`](https://github.com/slaclab/sc_linac_physics/commit/0a4173909fd5b4f8069ac09d22b04431a7c78fa7))


## v9.38.0 (2026-10-03)

### Continuous Integration

- Comment a live preview link on PRs that change an explainer
  ([#319](https://github.com/slaclab/sc_linac_physics/pull/319),
  [`18bea4f`](https://github.com/slaclab/sc_linac_physics/commit/18bea4ff1089aaadd24f698f841a3b20b27e1367))

- Stop trusting the fork's artifact in the explainer preview comment
  ([#319](https://github.com/slaclab/sc_linac_physics/pull/319),
  [`18bea4f`](https://github.com/slaclab/sc_linac_physics/commit/18bea4ff1089aaadd24f698f841a3b20b27e1367))

### Features

- **sim**: Randomize characterization outcome and show sim INFO logs
  ([#321](https://github.com/slaclab/sc_linac_physics/pull/321),
  [`0a7c8a7`](https://github.com/slaclab/sc_linac_physics/commit/0a7c8a7923af5f1b1513a37e2814753a18ae7718))


## v9.37.1 (2026-10-02)

### Bug Fixes

- **docs**: Re-point auto-tune explainer citations after #284/#294/#311
  ([#316](https://github.com/slaclab/sc_linac_physics/pull/316),
  [`9d4e013`](https://github.com/slaclab/sc_linac_physics/commit/9d4e01374a1c99b9acb669ef8282c3583db5ac70))

### Continuous Integration

- Run CI on merge queue groups ([#315](https://github.com/slaclab/sc_linac_physics/pull/315),
  [`b037f08`](https://github.com/slaclab/sc_linac_physics/commit/b037f081fb2ef284e66b7c45d8bbff05be1b5e31))

### Documentation

- Cite source by symbol and quoted line, not line number
  ([#316](https://github.com/slaclab/sc_linac_physics/pull/316),
  [`9d4e013`](https://github.com/slaclab/sc_linac_physics/commit/9d4e01374a1c99b9acb669ef8282c3583db5ac70))


## v9.37.0 (2026-10-02)

### Bug Fixes

- **docs**: Re-point auto-tune explainer citations after #284/#294/#311
  ([#314](https://github.com/slaclab/sc_linac_physics/pull/314),
  [`a86d623`](https://github.com/slaclab/sc_linac_physics/commit/a86d6236b0e7bff289387277627f12f4a4e66f6e))

### Documentation

- **rf-commissioning**: Flag hardware claims the repo does not establish
  ([#294](https://github.com/slaclab/sc_linac_physics/pull/294),
  [`a889fb7`](https://github.com/slaclab/sc_linac_physics/commit/a889fb76fd0b3a614b650e640d08ce23ffac9b84))

- **tuning**: Add an interactive auto-tune explainer
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Add the failure-mode table with fault injection
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Add the interactive convergence simulator
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Add the tune_config state diagram
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Address review findings on the tol factor port
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Correct the loop port's oracle coverage and labelling
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Derive the section 2 prose figures at runtime
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Document chirp vs SELA and the mid-tune chirp widening
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Document the commissioning stages
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Explain the SCALE PV as the source of Hz per microstep
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Fix inverted stepper_tol_factor docstring, drop dead breakpoint
  ([#311](https://github.com/slaclab/sc_linac_physics/pull/311),
  [`de654c2`](https://github.com/slaclab/sc_linac_physics/commit/de654c2cf5e4d630bc08cc1426a56f2a4f1769c4))

- **tuning**: Link the auto-tune explainer from the docs index
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Move the abort Inject button to the row it actually demonstrates
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Note that the explainer must be opened locally
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Port stepper_tol_factor to the explainer with a self-check
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Port the _auto_tune loop with hand-traced convergence checks
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Resync the explainer with main after #270, #286 and #287
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Scaffold the auto-tune explainer page
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

- **tuning**: Widen the detune slider and make the zero-step guard drivable
  ([#288](https://github.com/slaclab/sc_linac_physics/pull/288),
  [`cc9ba36`](https://github.com/slaclab/sc_linac_physics/commit/cc9ba36125b80ebe433599461d5ed25e67f7b215))

### Features

- **sc-linac**: Give LCLS-II-HE cavities their own loaded-Q window
  ([#284](https://github.com/slaclab/sc_linac_physics/pull/284),
  [`d8b1d39`](https://github.com/slaclab/sc_linac_physics/commit/d8b1d39a8ee46888abebf031758afd318e9714e1))


## v9.36.4 (2026-10-02)

### Bug Fixes

- **rf-commissioning**: Export the real FrequencyTuningDisplay
  ([#297](https://github.com/slaclab/sc_linac_physics/pull/297),
  [`bcdf00a`](https://github.com/slaclab/sc_linac_physics/commit/bcdf00a45f81835d459c8d81087aed57028436d9))


## v9.36.3 (2026-10-01)

### Documentation

- **claude-md**: Trim evidence paragraphs to cut per-turn context
  ([#310](https://github.com/slaclab/sc_linac_physics/pull/310),
  [`df6305d`](https://github.com/slaclab/sc_linac_physics/commit/df6305d0013d0bb96405d7cdd24f0f2aa143b457))

### Refactoring

- **sc-linac**: Share the characterization wait between both callers
  ([#306](https://github.com/slaclab/sc_linac_physics/pull/306),
  [`374d41e`](https://github.com/slaclab/sc_linac_physics/commit/374d41ed555b3540948eb030cfeacc5dfa094ac6))

### Testing

- **displays**: Register cryo signals display for teardown
  ([#309](https://github.com/slaclab/sc_linac_physics/pull/309),
  [`43f7b23`](https://github.com/slaclab/sc_linac_physics/commit/43f7b238c0afb97f22e14e365e99b00f4737d3de))

- **docs**: Check that file:line citations still point where they claim
  ([#305](https://github.com/slaclab/sc_linac_physics/pull/305),
  [`60e1fc9`](https://github.com/slaclab/sc_linac_physics/commit/60e1fc976ada17ebacf51df145ef4fadefa9616c))

- **docs**: Record the citation-window blind spot
  ([#312](https://github.com/slaclab/sc_linac_physics/pull/312),
  [`2e8114e`](https://github.com/slaclab/sc_linac_physics/commit/2e8114e4600e33188fa7831557507c58c3ee1c50))

- **docs**: Require a path prefix on every ambiguous citation
  ([#305](https://github.com/slaclab/sc_linac_physics/pull/305),
  [`60e1fc9`](https://github.com/slaclab/sc_linac_physics/commit/60e1fc976ada17ebacf51df145ef4fadefa9616c))

- **plot**: Guard against leaked QThreads, skipping pydm's RulesEngine
  ([#308](https://github.com/slaclab/sc_linac_physics/pull/308),
  [`6db7807`](https://github.com/slaclab/sc_linac_physics/commit/6db7807a4f9efda6a7201bfd932dd827fc0afad2))

- **plot**: Register display widgets for teardown to stop xdist worker crashes
  ([#308](https://github.com/slaclab/sc_linac_physics/pull/308),
  [`6db7807`](https://github.com/slaclab/sc_linac_physics/commit/6db7807a4f9efda6a7201bfd932dd827fc0afad2))

- **q0**: Stop a real CalibrationWorker thread from crashing xdist workers
  ([#307](https://github.com/slaclab/sc_linac_physics/pull/307),
  [`7a10aa9`](https://github.com/slaclab/sc_linac_physics/commit/7a10aa95a2bdf1657b216fe59efc63f8f1e2d7b5))


## v9.36.2 (2026-09-21)

### Bug Fixes

- **tests**: Stop the fault heatmap tests querying the live archiver
  ([#298](https://github.com/slaclab/sc_linac_physics/pull/298),
  [`e5d8626`](https://github.com/slaclab/sc_linac_physics/commit/e5d86266a05c66f516f3cfbb2fa1184ab06f717c))


## v9.36.1 (2026-09-16)

### Bug Fixes

- **sc-linac**: The stepper temperature limit is kelvin, not celsius
  ([#303](https://github.com/slaclab/sc_linac_physics/pull/303),
  [`1b2b6ef`](https://github.com/slaclab/sc_linac_physics/commit/1b2b6ef62964a938cd6eae15f7150901ae7a151f))

### Chores

- **ci**: Bump actions/deploy-pages in the github-actions group
  ([#296](https://github.com/slaclab/sc_linac_physics/pull/296),
  [`837f992`](https://github.com/slaclab/sc_linac_physics/commit/837f99259f289738c8f6676c231d4ea91e044f8a))

### Documentation

- **sc-linac**: Cite the tuner papers where the constants live
  ([#304](https://github.com/slaclab/sc_linac_physics/pull/304),
  [`910405d`](https://github.com/slaclab/sc_linac_physics/commit/910405d56f8a43871e6c3310a494fe5aea93dd53))

### Testing

- **q0**: Register Q0GUI widgets for teardown to stop xdist worker crashes
  ([#299](https://github.com/slaclab/sc_linac_physics/pull/299),
  [`fbe1e24`](https://github.com/slaclab/sc_linac_physics/commit/fbe1e24096ef47d8f27db36b19ef1e31cb35b0a6))


## v9.36.0 (2026-09-10)

### Bug Fixes

- Auto create BackendMachine when launching heatmap from CLI
  ([#291](https://github.com/slaclab/sc_linac_physics/pull/291),
  [`c9fd339`](https://github.com/slaclab/sc_linac_physics/commit/c9fd339435d8bd829b405a99b7c7c88d4dc760c1))

### Continuous Integration

- Add weekly stale PR reminder ([#283](https://github.com/slaclab/sc_linac_physics/pull/283),
  [`adb3174`](https://github.com/slaclab/sc_linac_physics/commit/adb31740e38da6774b3fa6c48dff33619385a28c))

- Run tests in parallel and measure coverage on one leg
  ([#292](https://github.com/slaclab/sc_linac_physics/pull/292),
  [`20fbbd7`](https://github.com/slaclab/sc_linac_physics/commit/20fbbd7ba16e14c0d8b4a51244304abdda0cb938))

### Documentation

- Tidy wording in the reviewer sections
  ([#283](https://github.com/slaclab/sc_linac_physics/pull/283),
  [`adb3174`](https://github.com/slaclab/sc_linac_physics/commit/adb31740e38da6774b3fa6c48dff33619385a28c))

- **claude-md**: Assert only what the code shows; add length budgets
  ([#293](https://github.com/slaclab/sc_linac_physics/pull/293),
  [`7e6b0da`](https://github.com/slaclab/sc_linac_physics/commit/7e6b0da208d807879759164993fe6537e14767fb))

### Features

- Add fault heatmap to CLI infrastructure
  ([#291](https://github.com/slaclab/sc_linac_physics/pull/291),
  [`c9fd339`](https://github.com/slaclab/sc_linac_physics/commit/c9fd339435d8bd829b405a99b7c7c88d4dc760c1))


## v9.35.0 (2026-09-08)

### Features

- **cavity-display**: Addressing SCLP-216 to add FBPDESSUM to faults
  ([#290](https://github.com/slaclab/sc_linac_physics/pull/290),
  [`415dcbc`](https://github.com/slaclab/sc_linac_physics/commit/415dcbcfc44696c379f3e3f52ffcad16c6249387))


## v9.34.1 (2026-09-03)

### Bug Fixes

- Mock data_loader in status panel reset test
  ([#277](https://github.com/slaclab/sc_linac_physics/pull/277),
  [`557b7ea`](https://github.com/slaclab/sc_linac_physics/commit/557b7ea121953fa2a38eb0a8de4f1a0c0aca2a36))

- Reset cavity status panel when loading new data
  ([#277](https://github.com/slaclab/sc_linac_physics/pull/277),
  [`557b7ea`](https://github.com/slaclab/sc_linac_physics/commit/557b7ea121953fa2a38eb0a8de4f1a0c0aca2a36))

### Continuous Integration

- **docs**: Publish docs/ to GitHub Pages with MkDocs Material
  ([#289](https://github.com/slaclab/sc_linac_physics/pull/289),
  [`13141ff`](https://github.com/slaclab/sc_linac_physics/commit/13141ffeb410cb8eb5c96dc08b7ad0efa03813c0))


## v9.34.0 (2026-08-21)

### Bug Fixes

- Remove redundant signed/direction fields from UI controller
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- Store hz_per_microstep as signed, remove redundant direction field
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#287](https://github.com/slaclab/sc_linac_physics/pull/287),
  [`d5b1b2d`](https://github.com/slaclab/sc_linac_physics/commit/d5b1b2d547cd270d2e309f5289e30c91ae4da927))

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#286](https://github.com/slaclab/sc_linac_physics/pull/286),
  [`ed8c13e`](https://github.com/slaclab/sc_linac_physics/commit/ed8c13eab817247739976f411dad0f80372e833e))

- **rf-commissioning**: Address review feedback on frequency tuning phase
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Align tuning UI controller with updated backend
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Raise probe sanity floor to 100 Hz
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Write stepper scale to SCALE_CALC.B, not derived SCALE
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **sc-linac**: Raise instead of hanging when tuner step estimate rounds to zero
  ([#287](https://github.com/slaclab/sc_linac_physics/pull/287),
  [`d5b1b2d`](https://github.com/slaclab/sc_linac_physics/commit/d5b1b2d547cd270d2e309f5289e30c91ae4da927))

- **sc_linac**: Cap chirp range on magnitude in find_chirp_range
  ([#286](https://github.com/slaclab/sc_linac_physics/pull/286),
  [`ed8c13e`](https://github.com/slaclab/sc_linac_physics/commit/ed8c13eab817247739976f411dad0f80372e833e))

- **sc_linac**: Report actual chirp magnitude in detune status message
  ([#286](https://github.com/slaclab/sc_linac_physics/pull/286),
  [`ed8c13e`](https://github.com/slaclab/sc_linac_physics/commit/ed8c13eab817247739976f411dad0f80372e833e))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#287](https://github.com/slaclab/sc_linac_physics/pull/287),
  [`d5b1b2d`](https://github.com/slaclab/sc_linac_physics/commit/d5b1b2d547cd270d2e309f5289e30c91ae4da927))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#286](https://github.com/slaclab/sc_linac_physics/pull/286),
  [`ed8c13e`](https://github.com/slaclab/sc_linac_physics/commit/ed8c13eab817247739976f411dad0f80372e833e))

### Features

- Frequency tuning phase backend logic
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- Frequency tuning UI — builders, controller, and displays
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Add frequency tuning UI
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Gate frequency tuning on DF_COLD, manage tune_config
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

- **rf-commissioning**: Require operator ack on stepper over-temp, drop auto cool-down
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

### Refactoring

- **rf-commissioning**: Drop unused df_cold_khz computed field
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))

### Testing

- **rf-commissioning**: Add frequency tuning controller tests, omit display from coverage
  ([#270](https://github.com/slaclab/sc_linac_physics/pull/270),
  [`ca62991`](https://github.com/slaclab/sc_linac_physics/commit/ca629914ea6d6669be1ef9db34516f82ee39971d))


## v9.33.1 (2026-08-13)

### Bug Fixes

- **ci**: Keep the size check non-gating and exclude assets from both views
  ([#281](https://github.com/slaclab/sc_linac_physics/pull/281),
  [`998e768`](https://github.com/slaclab/sc_linac_physics/commit/998e768abf1d3828faf65f4fb3cca3d22e6ac4ff))

### Chores

- **repo**: Add PR size, review routing, and operator-note tooling
  ([#281](https://github.com/slaclab/sc_linac_physics/pull/281),
  [`998e768`](https://github.com/slaclab/sc_linac_physics/commit/998e768abf1d3828faf65f4fb3cca3d22e6ac4ff))


## v9.33.0 (2026-08-11)

### Bug Fixes

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

### Chores

- Remove superpowers spec and plan docs
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

### Continuous Integration

- Trigger CI after rebase ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

### Features

- **rf-commissioning**: Add theme module and ActivityFeedWidget
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

- **rf-commissioning**: Apply muted dark theme across all UI layers
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

- **rf-commissioning**: UI polish and tab readability improvements
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))

- **rf-commissioning**: Visual redesign — muted dark palette, activity feed, centralized theme
  ([#279](https://github.com/slaclab/sc_linac_physics/pull/279),
  [`e8d949e`](https://github.com/slaclab/sc_linac_physics/commit/e8d949e2598f498ffbf9622da297e69f7c156b10))


## v9.32.0 (2026-07-27)

### Bug Fixes

- Store hz_per_microstep as signed, remove redundant direction field
  ([#269](https://github.com/slaclab/sc_linac_physics/pull/269),
  [`e2325de`](https://github.com/slaclab/sc_linac_physics/commit/e2325dec3d06947221eede5956f03ade62452266))

### Chores

- **ci**: Bump the github-actions group with 2 updates
  ([#276](https://github.com/slaclab/sc_linac_physics/pull/276),
  [`06eb80f`](https://github.com/slaclab/sc_linac_physics/commit/06eb80ff6be4110fa34c23845685bd49c1cd3970))

### Features

- Frequency tuning phase backend logic
  ([#269](https://github.com/slaclab/sc_linac_physics/pull/269),
  [`e2325de`](https://github.com/slaclab/sc_linac_physics/commit/e2325dec3d06947221eede5956f03ade62452266))

- **rf-commissioning**: Add frequency tuning phase backend logic
  ([#269](https://github.com/slaclab/sc_linac_physics/pull/269),
  [`e2325de`](https://github.com/slaclab/sc_linac_physics/commit/e2325dec3d06947221eede5956f03ade62452266))


## v9.31.0 (2026-07-16)

### Features

- **microphonics**: Add L4B linac support
  ([#275](https://github.com/slaclab/sc_linac_physics/pull/275),
  [`91b6e71`](https://github.com/slaclab/sc_linac_physics/commit/91b6e7192964059729c7837d5834f69f0cadc605))


## v9.30.0 (2026-07-16)

### Chores

- **ci**: Bump the github-actions group across 1 directory with 3 updates
  ([#273](https://github.com/slaclab/sc_linac_physics/pull/273),
  [`faf41df`](https://github.com/slaclab/sc_linac_physics/commit/faf41dff0290d01b49e817d0bc6206317bcdf9ad))

### Features

- Add fault heatmap to CLI infrastructure
  ([#274](https://github.com/slaclab/sc_linac_physics/pull/274),
  [`aab9c49`](https://github.com/slaclab/sc_linac_physics/commit/aab9c491047a292c0c506b0ca06a5c2af7d09d0e))


## v9.29.1 (2026-07-09)

### Bug Fixes

- **ci**: Pin GitHub Actions to full commit SHAs
  ([#272](https://github.com/slaclab/sc_linac_physics/pull/272),
  [`2c61cda`](https://github.com/slaclab/sc_linac_physics/commit/2c61cdab7799ef9dd2b52133ac37090c04b8dc3c))

### Chores

- **ci**: Add Dependabot to keep pinned Actions current
  ([#272](https://github.com/slaclab/sc_linac_physics/pull/272),
  [`2c61cda`](https://github.com/slaclab/sc_linac_physics/commit/2c61cdab7799ef9dd2b52133ac37090c04b8dc3c))


## v9.29.0 (2026-07-02)

### Bug Fixes

- **auto-setup**: Off-thread EPICS dispatch, PV error handling, and simulation correctness
  ([#271](https://github.com/slaclab/sc_linac_physics/pull/271),
  [`7cd710f`](https://github.com/slaclab/sc_linac_physics/commit/7cd710f636d2c9a4a707e303209222af83fdd44e))

- **sim**: Run cavity setup/shutdown in-process, fix segfault, HL piezo centering, and thread safety
  ([#271](https://github.com/slaclab/sc_linac_physics/pull/271),
  [`7cd710f`](https://github.com/slaclab/sc_linac_physics/commit/7cd710f636d2c9a4a707e303209222af83fdd44e))

### Features

- **auto-setup**: Off-thread EPICS dispatch, PV error handling, consistent abort/checkbox styling
  ([#271](https://github.com/slaclab/sc_linac_physics/pull/271),
  [`7cd710f`](https://github.com/slaclab/sc_linac_physics/commit/7cd710f636d2c9a4a707e303209222af83fdd44e))


## v9.28.0 (2026-07-01)

### Features

- **cavity-display**: Keep timestamped fault events from archiver fetches
  ([#267](https://github.com/slaclab/sc_linac_physics/pull/267),
  [`06a066f`](https://github.com/slaclab/sc_linac_physics/commit/06a066f930192937cd4a98d0ce14cd61980f0cf8))

- **heatmap**: Add time slider for scrubbing through fetched data
  ([#267](https://github.com/slaclab/sc_linac_physics/pull/267),
  [`06a066f`](https://github.com/slaclab/sc_linac_physics/commit/06a066f930192937cd4a98d0ce14cd61980f0cf8))


## v9.27.0 (2026-07-01)

### Bug Fixes

- Address review comments on FaultEvent
  ([#266](https://github.com/slaclab/sc_linac_physics/pull/266),
  [`25d1fcc`](https://github.com/slaclab/sc_linac_physics/commit/25d1fcc9e2e5c1fd4eb7595fc06901bfebbea1f9))

### Documentation

- Fix cavity count and color gradient description
  ([#261](https://github.com/slaclab/sc_linac_physics/pull/261),
  [`8569dce`](https://github.com/slaclab/sc_linac_physics/commit/8569dcebc5b1ebc044187ca2261b257122befa60))

- **heatmap**: Add README and code comments for fault heatmap
  ([#261](https://github.com/slaclab/sc_linac_physics/pull/261),
  [`8569dce`](https://github.com/slaclab/sc_linac_physics/commit/8569dcebc5b1ebc044187ca2261b257122befa60))

- **heatmap**: Move heatmap docs to docs/displays/
  ([#261](https://github.com/slaclab/sc_linac_physics/pull/261),
  [`8569dce`](https://github.com/slaclab/sc_linac_physics/commit/8569dcebc5b1ebc044187ca2261b257122befa60))

### Features

- **cavity-display**: Keep timestamped fault events from archiver fetches
  ([#266](https://github.com/slaclab/sc_linac_physics/pull/266),
  [`25d1fcc`](https://github.com/slaclab/sc_linac_physics/commit/25d1fcc9e2e5c1fd4eb7595fc06901bfebbea1f9))


## v9.26.0 (2026-06-30)

### Bug Fixes

- Handle scipy linregress NaN slope for identical x-values
  ([#268](https://github.com/slaclab/sc_linac_physics/pull/268),
  [`9dfb3b7`](https://github.com/slaclab/sc_linac_physics/commit/9dfb3b7de52714c043d5e0b878a7ee7c6866caac))

- Make hz_per_microstep signed, derive direction from sign
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))

- Round simulated detune to int and correct hz_per_microstep unit
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))

### Features

- Data models, DB schema, and simulation updates for frequency tuning
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))

- **rf-commissioning**: Flesh out frequency tuning infrastructure
  ([#263](https://github.com/slaclab/sc_linac_physics/pull/263),
  [`a4f4317`](https://github.com/slaclab/sc_linac_physics/commit/a4f431759968adf47b29734aef80152d0d8b48d8))


## v9.25.0 (2026-06-15)

### Bug Fixes

- Simulation service correctness fixes
  ([#265](https://github.com/slaclab/sc_linac_physics/pull/265),
  [`c319a97`](https://github.com/slaclab/sc_linac_physics/commit/c319a975745d338fa5a4ea07b37b5d99ca5ff887))

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#265](https://github.com/slaclab/sc_linac_physics/pull/265),
  [`c319a97`](https://github.com/slaclab/sc_linac_physics/commit/c319a975745d338fa5a4ea07b37b5d99ca5ff887))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#265](https://github.com/slaclab/sc_linac_physics/pull/265),
  [`c319a97`](https://github.com/slaclab/sc_linac_physics/commit/c319a975745d338fa5a4ea07b37b5d99ca5ff887))

### Features

- Redesign auto setup UI with dark theme and drill-down navigation
  ([#265](https://github.com/slaclab/sc_linac_physics/pull/265),
  [`c319a97`](https://github.com/slaclab/sc_linac_physics/commit/c319a975745d338fa5a4ea07b37b5d99ca5ff887))

- **auto-setup**: Redesign UI with tile hierarchy, status indicators, lock support, and editable
  notes ([#265](https://github.com/slaclab/sc_linac_physics/pull/265),
  [`c319a97`](https://github.com/slaclab/sc_linac_physics/commit/c319a975745d338fa5a4ea07b37b5d99ca5ff887))


## v9.24.1 (2026-05-27)

### Bug Fixes

- Mock RFControls in quench test to prevent PyDMSpinbox CI failures
  ([#248](https://github.com/slaclab/sc_linac_physics/pull/248),
  [`03649d1`](https://github.com/slaclab/sc_linac_physics/commit/03649d10ba570b081a80638b711400c0761e825d))


## v9.24.0 (2026-05-26)

### Bug Fixes

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#260](https://github.com/slaclab/sc_linac_physics/pull/260),
  [`4458173`](https://github.com/slaclab/sc_linac_physics/commit/44581738dc81a506000a27ab76c905d920296155))

- **tests**: Update macOS path assertions and add ssa_cal coverage
  ([#260](https://github.com/slaclab/sc_linac_physics/pull/260),
  [`4458173`](https://github.com/slaclab/sc_linac_physics/commit/44581738dc81a506000a27ab76c905d920296155))

### Features

- **sim**: Add EPICS alarm states to simulation and fix tutorial alarm display
  ([#260](https://github.com/slaclab/sc_linac_physics/pull/260),
  [`4458173`](https://github.com/slaclab/sc_linac_physics/commit/44581738dc81a506000a27ab76c905d920296155))


## v9.23.2 (2026-05-21)

### Bug Fixes

- **platform_paths**: Scope macOS paths under ~/.sc_linac_physics
  ([#259](https://github.com/slaclab/sc_linac_physics/pull/259),
  [`f369b97`](https://github.com/slaclab/sc_linac_physics/commit/f369b974f8ada09da3a5fe9f01dd9063580b0c47))

### Documentation

- **getting_started**: Add PyDM onboarding guide with three exercises
  ([#258](https://github.com/slaclab/sc_linac_physics/pull/258),
  [`d19a9d5`](https://github.com/slaclab/sc_linac_physics/commit/d19a9d50e305a1ef96d46e3db840f91c5d72f82c))


## v9.23.1 (2026-05-18)

### Bug Fixes

- **ci**: Address Copilot review comments
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Address Copilot review comments
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Fall back to 3.12 when PRODUCTION_PYTHON var is not set
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Fall back to 3.12 when PRODUCTION_PYTHON var is not set
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Move continue-on-error inside reusable workflow
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Move continue-on-error inside reusable workflow
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Move matrix inside reusable workflow to fix dynamic matrix limitation
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Move matrix inside reusable workflow to fix dynamic matrix limitation
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Replace heredoc with single-line python3 -c in _package.yml
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Replace heredoc with single-line python3 -c in _package.yml
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Resolve workflow file validation errors
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Resolve workflow file validation errors
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

### Continuous Integration

- Move version-matrix Python script to .github/scripts/
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- Move version-matrix Python script to .github/scripts/
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

### Documentation

- **ci**: Update README, docs, and refactor workflows
  ([#257](https://github.com/slaclab/sc_linac_physics/pull/257),
  [`1dd95cd`](https://github.com/slaclab/sc_linac_physics/commit/1dd95cdeb8c73680673a01ea785fd255b35e6daa))

- **ci**: Update README, docs, and refactor workflows
  ([#256](https://github.com/slaclab/sc_linac_physics/pull/256),
  [`f82e997`](https://github.com/slaclab/sc_linac_physics/commit/f82e99777ea61c227e251dcdf2f41929256b0d23))

- **ci**: Update README, docs, and refactor workflows
  ([#255](https://github.com/slaclab/sc_linac_physics/pull/255),
  [`15363ca`](https://github.com/slaclab/sc_linac_physics/commit/15363ca94708c5514d64c0ac703db9a7ecfe836e))


## v9.23.0 (2026-05-15)

### Features

- **rf-commissioning-ui**: Add linac-based CM filtering and sync header selections
  ([#253](https://github.com/slaclab/sc_linac_physics/pull/253),
  [`d3460a8`](https://github.com/slaclab/sc_linac_physics/commit/d3460a8fc6cad2f8b98b58bfb603b49a06b2b246))


## v9.22.2 (2026-05-14)

### Refactoring

- **rf-commissioning**: Add session facade methods and extract MagnetCheckoutDialog
  ([#251](https://github.com/slaclab/sc_linac_physics/pull/251),
  [`2a97115`](https://github.com/slaclab/sc_linac_physics/commit/2a97115cbf004537955163f9cb004205fe99cbc9))

- **rf-commissioning**: Convert ui/container modules to mixins, inherit in display
  ([#251](https://github.com/slaclab/sc_linac_physics/pull/251),
  [`2a97115`](https://github.com/slaclab/sc_linac_physics/commit/2a97115cbf004537955163f9cb004205fe99cbc9))


## v9.22.1 (2026-05-14)

### Refactoring

- **rf-commissioning**: Add session facade methods and extract MagnetCheckoutDialog
  ([#250](https://github.com/slaclab/sc_linac_physics/pull/250),
  [`61edff7`](https://github.com/slaclab/sc_linac_physics/commit/61edff77857c087c91502d7019fff671c87d00cf))


## v9.22.0 (2026-05-13)

### Features

- **rf-commissioning**: Implement SSA Calibration Phase
  ([#247](https://github.com/slaclab/sc_linac_physics/pull/247),
  [`4f75f54`](https://github.com/slaclab/sc_linac_physics/commit/4f75f543ab9038f15010b239f7746236286e9760))

- **rf-commissioning**: Introducing SSA Calibration phase
  ([#247](https://github.com/slaclab/sc_linac_physics/pull/247),
  [`4f75f54`](https://github.com/slaclab/sc_linac_physics/commit/4f75f543ab9038f15010b239f7746236286e9760))

- **rf-commissioning**: Polish SSA Calibration phase UI and simulation
  ([#247](https://github.com/slaclab/sc_linac_physics/pull/247),
  [`4f75f54`](https://github.com/slaclab/sc_linac_physics/commit/4f75f543ab9038f15010b239f7746236286e9760))

### Testing

- Patching failing tests ([#247](https://github.com/slaclab/sc_linac_physics/pull/247),
  [`4f75f54`](https://github.com/slaclab/sc_linac_physics/commit/4f75f543ab9038f15010b239f7746236286e9760))

- **rf-commissioning**: Add test coverage for SSA Calibration phase
  ([#247](https://github.com/slaclab/sc_linac_physics/pull/247),
  [`4f75f54`](https://github.com/slaclab/sc_linac_physics/commit/4f75f543ab9038f15010b239f7746236286e9760))


## v9.21.0 (2026-05-11)

### Bug Fixes

- **simulation**: Wait for caproto-repeater to bind before continuing
  ([#246](https://github.com/slaclab/sc_linac_physics/pull/246),
  [`65c39fc`](https://github.com/slaclab/sc_linac_physics/commit/65c39fc36e3d7b069188c7d6aaa7160b999f092b))

### Documentation

- **rf-commissioning**: Update architecture and usage documentation
  ([#246](https://github.com/slaclab/sc_linac_physics/pull/246),
  [`65c39fc`](https://github.com/slaclab/sc_linac_physics/commit/65c39fc36e3d7b069188c7d6aaa7160b999f092b))

### Features

- **rf-commissioning**: Add multi-phase commissioning screen with CLI launcher
  ([#246](https://github.com/slaclab/sc_linac_physics/pull/246),
  [`65c39fc`](https://github.com/slaclab/sc_linac_physics/commit/65c39fc36e3d7b069188c7d6aaa7160b999f092b))


## v9.20.0 (2026-05-11)

### Features

- **rf-commissioning**: Add batch Piezo Pre-RF runner for multi-cavity execution
  ([#245](https://github.com/slaclab/sc_linac_physics/pull/245),
  [`9655288`](https://github.com/slaclab/sc_linac_physics/commit/96552883f54abe5595bc8bf11073701c229c044a))

- **rf-commissioning**: Add Piezo Pre-RF single-cavity display and controller
  ([#245](https://github.com/slaclab/sc_linac_physics/pull/245),
  [`9655288`](https://github.com/slaclab/sc_linac_physics/commit/96552883f54abe5595bc8bf11073701c229c044a))


## v9.19.1 (2026-05-10)

### Bug Fixes

- Address Copilot review feedback
  ([`b5507f8`](https://github.com/slaclab/sc_linac_physics/commit/b5507f8285639a9700e190646e1b76ed42b482fe))


## v9.19.0 (2026-05-08)

### Features

- **rf-commissioning**: Add Piezo Pre-RF single-cavity display and controller
  ([#244](https://github.com/slaclab/sc_linac_physics/pull/244),
  [`5caaedc`](https://github.com/slaclab/sc_linac_physics/commit/5caaedc19506b2421a5517fe6888e87172b080d0))


## v9.18.0 (2026-05-08)

### Features

- **microphonics**: Add Select All CMs button with multi-CM guard
  ([#191](https://github.com/slaclab/sc_linac_physics/pull/191),
  [`ff9d2a5`](https://github.com/slaclab/sc_linac_physics/commit/ff9d2a5df8ce6fb03514850d8c43932ce0bed72b))


## v9.17.1 (2026-05-08)

### Bug Fixes

- **rf-commissioning**: Fix status presentation logic and add Result column to history
  ([#243](https://github.com/slaclab/sc_linac_physics/pull/243),
  [`bc8e762`](https://github.com/slaclab/sc_linac_physics/commit/bc8e7628e252e519b9bb52706e9485f381b50a33))


## v9.17.0 (2026-05-07)

### Features

- **rf-commissioning**: Add passed property to phase data models and fix history-start bug
  ([#242](https://github.com/slaclab/sc_linac_physics/pull/242),
  [`7856d43`](https://github.com/slaclab/sc_linac_physics/commit/7856d43474ddf82e7599a9e44d8d3bc1b76c0490))

### Testing

- **rf_commissioning**: Strengthen import boundary checks for package-root imports
  ([#242](https://github.com/slaclab/sc_linac_physics/pull/242),
  [`7856d43`](https://github.com/slaclab/sc_linac_physics/commit/7856d43474ddf82e7599a9e44d8d3bc1b76c0490))


## v9.16.1 (2026-05-07)

### Bug Fixes

- **simulation**: Fix VPN/beacon compat and piezo enum handling
  ([#241](https://github.com/slaclab/sc_linac_physics/pull/241),
  [`16eda9b`](https://github.com/slaclab/sc_linac_physics/commit/16eda9bd556aab97091afa01872e6aad1d819fcc))

### Chores

- Addressing PR comments ([#241](https://github.com/slaclab/sc_linac_physics/pull/241),
  [`16eda9b`](https://github.com/slaclab/sc_linac_physics/commit/16eda9bd556aab97091afa01872e6aad1d819fcc))


## v9.16.0 (2026-05-07)

### Chores

- Addressing copilot PR comments ([#240](https://github.com/slaclab/sc_linac_physics/pull/240),
  [`cc43c04`](https://github.com/slaclab/sc_linac_physics/commit/cc43c04e2837507cfb6240bcf0e487007974657e))

### Features

- **rf-commissioning**: Add UI container state layer and remove legacy display components
  ([#240](https://github.com/slaclab/sc_linac_physics/pull/240),
  [`cc43c04`](https://github.com/slaclab/sc_linac_physics/commit/cc43c04e2837507cfb6240bcf0e487007974657e))

- **rf-commissioning**: Add UI container state layer, dialog widgets, and tests
  ([#240](https://github.com/slaclab/sc_linac_physics/pull/240),
  [`cc43c04`](https://github.com/slaclab/sc_linac_physics/commit/cc43c04e2837507cfb6240bcf0e487007974657e))


## v9.15.0 (2026-05-06)

### Bug Fixes

- **rf-commissioning**: Pass tmp_path db to CommissioningSession in display tests
  ([#238](https://github.com/slaclab/sc_linac_physics/pull/238),
  [`1e02157`](https://github.com/slaclab/sc_linac_physics/commit/1e02157570b2e0f04afc9a2e02bee190ed7b2f70))

- **rf-commissioning**: Remove PiezoPreRFDisplay from ui/__init__ on foundation branch
  ([#238](https://github.com/slaclab/sc_linac_physics/pull/238),
  [`1e02157`](https://github.com/slaclab/sc_linac_physics/commit/1e02157570b2e0f04afc9a2e02bee190ed7b2f70))

### Features

- **rf-commissioning**: Add UI builder infrastructure and phase display components
  ([#238](https://github.com/slaclab/sc_linac_physics/pull/238),
  [`1e02157`](https://github.com/slaclab/sc_linac_physics/commit/1e02157570b2e0f04afc9a2e02bee190ed7b2f70))

### Testing

- **rf-commissioning**: Add display and phase_display_base coverage tests
  ([#238](https://github.com/slaclab/sc_linac_physics/pull/238),
  [`1e02157`](https://github.com/slaclab/sc_linac_physics/commit/1e02157570b2e0f04afc9a2e02bee190ed7b2f70))


## v9.14.0 (2026-05-05)

### Bug Fixes

- Patching init to fix import error ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))

- Removing piezo status fallbacks ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))

### Chores

- Addressing copilot feedback ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))

### Documentation

- Add codebase documentation for onboarding
  ([#236](https://github.com/slaclab/sc_linac_physics/pull/236),
  [`874269e`](https://github.com/slaclab/sc_linac_physics/commit/874269eb08b11e564e8aac8f669086fb58539870))

- **readme**: Fix factual errors and link to docs/
  ([#236](https://github.com/slaclab/sc_linac_physics/pull/236),
  [`874269e`](https://github.com/slaclab/sc_linac_physics/commit/874269eb08b11e564e8aac8f669086fb58539870))

- **readme**: Rewrite for clarity and onboarding
  ([#236](https://github.com/slaclab/sc_linac_physics/pull/236),
  [`874269e`](https://github.com/slaclab/sc_linac_physics/commit/874269eb08b11e564e8aac8f669086fb58539870))

### Features

- **rf-commissioning**: Add commissioning piezo and simulator support
  ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))

### Refactoring

- **rf-commissioning**: Align workflow semantics and persistence helpers
  ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))

### Testing

- Adding commissioning piezo test coverage
  ([#235](https://github.com/slaclab/sc_linac_physics/pull/235),
  [`baa9bba`](https://github.com/slaclab/sc_linac_physics/commit/baa9bba943153643f992b7007cb9c22284405a0f))


## v9.13.1 (2026-05-04)

### Bug Fixes

- Patching init to fix import error ([#234](https://github.com/slaclab/sc_linac_physics/pull/234),
  [`8a75739`](https://github.com/slaclab/sc_linac_physics/commit/8a75739939dc7908872ccc2facc6003cf19df77d))

### Refactoring

- **rf-commissioning**: Align workflow semantics and persistence helpers
  ([#234](https://github.com/slaclab/sc_linac_physics/pull/234),
  [`8a75739`](https://github.com/slaclab/sc_linac_physics/commit/8a75739939dc7908872ccc2facc6003cf19df77d))


## v9.13.0 (2026-04-27)

### Features

- **rf-commissioning**: Add session workflow manager and phase framework
  ([#233](https://github.com/slaclab/sc_linac_physics/pull/233),
  [`64de999`](https://github.com/slaclab/sc_linac_physics/commit/64de999f8d495a5873a323108a0058ecf17fb115))


## v9.12.0 (2026-04-20)

### Features

- **rf-commissioning**: Add SQLite persistence module with repository architecture
  ([#232](https://github.com/slaclab/sc_linac_physics/pull/232),
  [`7bb7188`](https://github.com/slaclab/sc_linac_physics/commit/7bb71887ae6ed28654784c7afbc758439bb362aa))


## v9.11.0 (2026-04-17)

### Features

- **rf-commissioning**: Add data models and phase registry for cavity commissioning workflow
  ([#221](https://github.com/slaclab/sc_linac_physics/pull/221),
  [`f380f8b`](https://github.com/slaclab/sc_linac_physics/commit/f380f8b13f40eff603dcbdd856119d4224adca8c))

- **rf-commissioning**: Add RF commissioning data models and phase tracking
  ([#221](https://github.com/slaclab/sc_linac_physics/pull/221),
  [`f380f8b`](https://github.com/slaclab/sc_linac_physics/commit/f380f8b13f40eff603dcbdd856119d4224adca8c))


## v9.10.1 (2026-04-04)

### Refactoring

- **tuning/state**: Finalize tune-status naming and remove cavityops aliases
  ([#230](https://github.com/slaclab/sc_linac_physics/pull/230),
  [`47a286c`](https://github.com/slaclab/sc_linac_physics/commit/47a286c194ae7c82883b6e32c52384e85176e94c))

- **tuning/state**: Organize JSON output in dedicated directory
  ([#230](https://github.com/slaclab/sc_linac_physics/pull/230),
  [`47a286c`](https://github.com/slaclab/sc_linac_physics/commit/47a286c194ae7c82883b6e32c52384e85176e94c))

- **tuning/state**: Rename cavityops modules to tune_status, simplify paths
  ([#230](https://github.com/slaclab/sc_linac_physics/pull/230),
  [`47a286c`](https://github.com/slaclab/sc_linac_physics/commit/47a286c194ae7c82883b6e32c52384e85176e94c))

- **tuning/state**: Unify platform detection and centralize logging
  ([#230](https://github.com/slaclab/sc_linac_physics/pull/230),
  [`47a286c`](https://github.com/slaclab/sc_linac_physics/commit/47a286c194ae7c82883b6e32c52384e85176e94c))


## v9.10.0 (2026-03-25)

### Features

- **cavity-display**: Add heatmap cavity and cryomodule widgets
  ([#229](https://github.com/slaclab/sc_linac_physics/pull/229),
  [`ec39368`](https://github.com/slaclab/sc_linac_physics/commit/ec393683f0dc58f7c548483666a49b19f053d5b3))


## v9.9.0 (2026-03-23)

### Bug Fixes

- **cavity-display**: Resolve code review findings
  ([#227](https://github.com/slaclab/sc_linac_physics/pull/227),
  [`3514a00`](https://github.com/slaclab/sc_linac_physics/commit/3514a00f5a4b086cba89fec10ab7e2f15adcf518))

### Features

- **cavity-display**: Add screenshot and audio alert integration
  ([#227](https://github.com/slaclab/sc_linac_physics/pull/227),
  [`3514a00`](https://github.com/slaclab/sc_linac_physics/commit/3514a00f5a4b086cba89fec10ab7e2f15adcf518))

- **cavity-display**: Integrate audio alert system into main display
  ([#227](https://github.com/slaclab/sc_linac_physics/pull/227),
  [`3514a00`](https://github.com/slaclab/sc_linac_physics/commit/3514a00f5a4b086cba89fec10ab7e2f15adcf518))


## v9.8.0 (2026-03-16)

### Bug Fixes

- **cavity display**: Fix channel management and acknowledgment lifecycle
  ([#225](https://github.com/slaclab/sc_linac_physics/pull/225),
  [`3fbf0ac`](https://github.com/slaclab/sc_linac_physics/commit/3fbf0ac16056b5c460082db3887dd7243e873f5f))

### Features

- **cavity-display**: Add alarm acknowledgment to cavity context menu
  ([#225](https://github.com/slaclab/sc_linac_physics/pull/225),
  [`3fbf0ac`](https://github.com/slaclab/sc_linac_physics/commit/3fbf0ac16056b5c460082db3887dd7243e873f5f))

- **cavity-display**: Add audio alert manager and tests
  ([#226](https://github.com/slaclab/sc_linac_physics/pull/226),
  [`6e182d0`](https://github.com/slaclab/sc_linac_physics/commit/6e182d03b84fd5c1444e7b4129a90718e17d7036))


## v9.7.0 (2026-02-27)

### Bug Fixes

- Adding severity_changed signal ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- Patching right click not working ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- Putting accidentally deleted flag back
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Patch status bar
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Restore original SSA visibility rule
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

### Features

- **cavity-display**: Add alarm sidebar with responsive design
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Add cryomodule status indicators
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Add search and filter functionality
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Add settings persistence and status bar
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

- **cavity-display**: Enhance cavity widget with context menu and signals
  ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))

### Testing

- Patching failing tests ([#213](https://github.com/slaclab/sc_linac_physics/pull/213),
  [`8172167`](https://github.com/slaclab/sc_linac_physics/commit/81721671117d0adcd813408c1b3d94596ab79f38))


## v9.6.0 (2026-02-26)

### Bug Fixes

- Adding severity_changed signal ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- Patching right click not working ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- Putting accidentally deleted flag back
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- **cavity-display**: Patch status bar
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- **cavity-display**: Restore original SSA visibility rule
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

### Features

- **cavity-display**: Add alarm sidebar with responsive design
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- **cavity-display**: Add search and filter functionality
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- **cavity-display**: Add settings persistence and status bar
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

- **cavity-display**: Enhance cavity widget with context menu and signals
  ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))

### Testing

- Patching failing tests ([#212](https://github.com/slaclab/sc_linac_physics/pull/212),
  [`17e168b`](https://github.com/slaclab/sc_linac_physics/commit/17e168b5d3d24c87a646a28d204e8d13d89786bb))


## v9.5.0 (2026-02-23)

### Bug Fixes

- **cavity-display**: Patch status bar
  ([#210](https://github.com/slaclab/sc_linac_physics/pull/210),
  [`2f84421`](https://github.com/slaclab/sc_linac_physics/commit/2f84421dc59d67240c4a8d83b9d61172fd9d267b))

### Features

- **cavity-display**: Add search and filter functionality
  ([#210](https://github.com/slaclab/sc_linac_physics/pull/210),
  [`2f84421`](https://github.com/slaclab/sc_linac_physics/commit/2f84421dc59d67240c4a8d83b9d61172fd9d267b))

- **cavity-display**: Add settings persistence and status bar
  ([#210](https://github.com/slaclab/sc_linac_physics/pull/210),
  [`2f84421`](https://github.com/slaclab/sc_linac_physics/commit/2f84421dc59d67240c4a8d83b9d61172fd9d267b))


## v9.4.0 (2026-02-23)

### Bug Fixes

- **cavity-display**: Patch status bar
  ([#209](https://github.com/slaclab/sc_linac_physics/pull/209),
  [`cbd9e1b`](https://github.com/slaclab/sc_linac_physics/commit/cbd9e1bd9cff39b62c34028b4842d5f2d3095ca6))

### Features

- **cavity-display**: Add settings persistence and status bar
  ([#209](https://github.com/slaclab/sc_linac_physics/pull/209),
  [`cbd9e1b`](https://github.com/slaclab/sc_linac_physics/commit/cbd9e1bd9cff39b62c34028b4842d5f2d3095ca6))


## v9.3.0 (2026-02-19)

### Bug Fixes

- **cavity-display**: Patch status bar
  ([#211](https://github.com/slaclab/sc_linac_physics/pull/211),
  [`4ad97df`](https://github.com/slaclab/sc_linac_physics/commit/4ad97df7c7ac13a7b47622a0bba37dd6c0d379fe))

### Features

- **cavity-display**: Add alarm sidebar with responsive design
  ([#211](https://github.com/slaclab/sc_linac_physics/pull/211),
  [`4ad97df`](https://github.com/slaclab/sc_linac_physics/commit/4ad97df7c7ac13a7b47622a0bba37dd6c0d379fe))

- **cavity-display**: Add search and filter functionality
  ([#211](https://github.com/slaclab/sc_linac_physics/pull/211),
  [`4ad97df`](https://github.com/slaclab/sc_linac_physics/commit/4ad97df7c7ac13a7b47622a0bba37dd6c0d379fe))

- **cavity-display**: Add settings persistence and status bar
  ([#211](https://github.com/slaclab/sc_linac_physics/pull/211),
  [`4ad97df`](https://github.com/slaclab/sc_linac_physics/commit/4ad97df7c7ac13a7b47622a0bba37dd6c0d379fe))

### Testing

- **cavity-display**: Add tests and improve fault heatmap utilities
  ([#200](https://github.com/slaclab/sc_linac_physics/pull/200),
  [`29288c8`](https://github.com/slaclab/sc_linac_physics/commit/29288c89e8f8c33c1977df99c737ec435ecd6de1))


## v9.2.1 (2026-02-13)

### Refactoring

- **cavity-display**: Restructure machine layout with linac sections
  ([#204](https://github.com/slaclab/sc_linac_physics/pull/204),
  [`a678f75`](https://github.com/slaclab/sc_linac_physics/commit/a678f754b0725e6f3f9ca2b1deaba93e77b4b055))


## v9.2.0 (2026-02-13)

### Chores

- Patching test ([#203](https://github.com/slaclab/sc_linac_physics/pull/203),
  [`8d14dc8`](https://github.com/slaclab/sc_linac_physics/commit/8d14dc84a2b3e9db3fb5d53e08f01e73e6b1c3f3))

- Patching tests ([#203](https://github.com/slaclab/sc_linac_physics/pull/203),
  [`8d14dc8`](https://github.com/slaclab/sc_linac_physics/commit/8d14dc84a2b3e9db3fb5d53e08f01e73e6b1c3f3))

### Features

- **cavity-display**: Add zoom and scaling system
  ([#203](https://github.com/slaclab/sc_linac_physics/pull/203),
  [`8d14dc8`](https://github.com/slaclab/sc_linac_physics/commit/8d14dc84a2b3e9db3fb5d53e08f01e73e6b1c3f3))


## v9.1.0 (2026-02-12)

### Chores

- Patching tests ([#201](https://github.com/slaclab/sc_linac_physics/pull/201),
  [`029b946`](https://github.com/slaclab/sc_linac_physics/commit/029b946c2dd3a87ece6fc6cc2fa6b4d9f72609aa))

- Rerunning black ([#202](https://github.com/slaclab/sc_linac_physics/pull/202),
  [`9b3cde7`](https://github.com/slaclab/sc_linac_physics/commit/9b3cde7017f06c541b3b71ac56bb2520899a251c))

- Rerunning black ([#201](https://github.com/slaclab/sc_linac_physics/pull/201),
  [`029b946`](https://github.com/slaclab/sc_linac_physics/commit/029b946c2dd3a87ece6fc6cc2fa6b4d9f72609aa))

### Features

- Add is_currently_faulted() method to Fault class
  ([#202](https://github.com/slaclab/sc_linac_physics/pull/202),
  [`9b3cde7`](https://github.com/slaclab/sc_linac_physics/commit/9b3cde7017f06c541b3b71ac56bb2520899a251c))

- L4B Support ([#201](https://github.com/slaclab/sc_linac_physics/pull/201),
  [`029b946`](https://github.com/slaclab/sc_linac_physics/commit/029b946c2dd3a87ece6fc6cc2fa6b4d9f72609aa))

### Testing

- Add unit tests for cryomodule service components
  ([#197](https://github.com/slaclab/sc_linac_physics/pull/197),
  [`df12c01`](https://github.com/slaclab/sc_linac_physics/commit/df12c01742cb6fad48fb629689fc39b80808dfcc))


## v9.0.0 (2026-01-23)

### Chores

- Patching failing tests ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

- Patching mock pv ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

- Reduce cyclomatic complexity ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

### Features

- **cavity-display**: Add logging, error handling, and graceful shutdown
  ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

- **cavity-display**: Auto-enable debug mode on macOS
  ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

- **cavity-display**: Optimize cavity fault monitoring with batch PV initialization and improved
  logging ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

### Performance Improvements

- **cavity_display**: Optimize fault checking with batch PV reads
  ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

### Refactoring

- Restructure EPICS utils into modular package
  ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))

- **cavity_display**: Remove redundant fault PV initialization
  ([#171](https://github.com/slaclab/sc_linac_physics/pull/171),
  [`f802dbc`](https://github.com/slaclab/sc_linac_physics/commit/f802dbc401de1eaf368b1e73296eb41bfc00ce80))


## v8.7.0 (2026-01-05)

### Features

- Add reusable tooltip utility for pyqtgraph plots
  ([#196](https://github.com/slaclab/sc_linac_physics/pull/196),
  [`097c0c3`](https://github.com/slaclab/sc_linac_physics/commit/097c0c3d0699cc62623258c4fd19510ff0aedf49))


## v8.6.0 (2025-12-19)

### Features

- **simulation**: Add cryogenic helium service logic with JT valve and heater control
  ([#195](https://github.com/slaclab/sc_linac_physics/pull/195),
  [`c1e9fb6`](https://github.com/slaclab/sc_linac_physics/commit/c1e9fb6833cb80f86a4848210a8eff60197c24d0))


## v8.5.1 (2025-12-17)

### Refactoring

- **quench**: Optimize batch reset processing and improve tracking
  ([#193](https://github.com/slaclab/sc_linac_physics/pull/193),
  [`9186530`](https://github.com/slaclab/sc_linac_physics/commit/918653046932caf3f39db26c56f9c9f42ca3357f))


## v8.5.0 (2025-12-13)

### Features

- **cryomodule-plots**: Remove heater signals and set JT valve range to 0-80%
  ([#194](https://github.com/slaclab/sc_linac_physics/pull/194),
  [`2abfea5`](https://github.com/slaclab/sc_linac_physics/commit/2abfea563851e8e18dbf823a5c63f3f2f6bb8884))


## v8.4.0 (2025-12-12)

### Chores

- **tuner**: Patching failing tests ([#192](https://github.com/slaclab/sc_linac_physics/pull/192),
  [`5192bb0`](https://github.com/slaclab/sc_linac_physics/commit/5192bb050d836dcbea5a04db7693dc5e885479db))

### Features

- **tuning**: Improve error handling and UI layout with resizable splitters
  ([#192](https://github.com/slaclab/sc_linac_physics/pull/192),
  [`5192bb0`](https://github.com/slaclab/sc_linac_physics/commit/5192bb050d836dcbea5a04db7693dc5e885479db))

### Testing

- Add comprehensive unit and integration tests for tuning GUI
  ([#190](https://github.com/slaclab/sc_linac_physics/pull/190),
  [`58f619a`](https://github.com/slaclab/sc_linac_physics/commit/58f619aee2f8fc2f9da9141260ecccb8df22b5d2))

- Replace failing fault count display tests with simplified version
  ([#188](https://github.com/slaclab/sc_linac_physics/pull/188),
  [`058fe51`](https://github.com/slaclab/sc_linac_physics/commit/058fe5143f76f5170ca670df76d8d7b2ec2ed3c4))


## v8.3.2 (2025-12-10)

### Bug Fixes

- **cli**: Apply stylesheets to child windows in PyDM launcher
  ([#187](https://github.com/slaclab/sc_linac_physics/pull/187),
  [`ee10d35`](https://github.com/slaclab/sc_linac_physics/commit/ee10d35828b923bac959850296ce2f5767546c19))


## v8.3.1 (2025-12-10)

### Refactoring

- **constants**: Derive VALID_LINACS from linac_utils instead of hardcoding
  ([#184](https://github.com/slaclab/sc_linac_physics/pull/184),
  [`421dfca`](https://github.com/slaclab/sc_linac_physics/commit/421dfcac793992274147915f2b4e760a6b2ec0e7))

- **microphonics**: Centralize constants and fix timer leak
  ([#184](https://github.com/slaclab/sc_linac_physics/pull/184),
  [`421dfca`](https://github.com/slaclab/sc_linac_physics/commit/421dfcac793992274147915f2b4e760a6b2ec0e7))

- **microphonics**: Move constants to dedicated module and fix timer leak
  ([#184](https://github.com/slaclab/sc_linac_physics/pull/184),
  [`421dfca`](https://github.com/slaclab/sc_linac_physics/commit/421dfcac793992274147915f2b4e760a6b2ec0e7))


## v8.3.0 (2025-12-09)

### Features

- **displays**: Add reusable embeddable archiver plot component
  ([#186](https://github.com/slaclab/sc_linac_physics/pull/186),
  [`28bdac7`](https://github.com/slaclab/sc_linac_physics/commit/28bdac78c7f33eff53bd04246e3bef9e29387cc1))


## v8.2.0 (2025-12-09)

### Features

- **tuning**: Enhance status label readability and alarm visibility
  ([#185](https://github.com/slaclab/sc_linac_physics/pull/185),
  [`2580923`](https://github.com/slaclab/sc_linac_physics/commit/2580923c7a32499664805f348903e1980d57cbec))


## v8.1.0 (2025-12-08)

### Chores

- Adding new features instead of replacing old ones
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- Patching failing test ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

### Features

- **tuning**: Add launcher functionality to TuneCavity
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Add RF usage toggle confirmation dialog
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Add TuneRack class for launcher integration
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Adding support for tune racks in tuning gui
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Redesign GUI with compact layout, launcher integration, and logging
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

### Refactoring

- **tuning**: Add compact mode and improve GUI layout
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Removing unused QThread worker classes
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))

- **tuning**: Standardize cavity section button labels in GUI
  ([#182](https://github.com/slaclab/sc_linac_physics/pull/182),
  [`958f2ba`](https://github.com/slaclab/sc_linac_physics/commit/958f2ba9ba4f96405e28b8daa98a0d29d705bd94))


## v8.0.0 (2025-12-08)

### Chores

- Adding new features instead of replacing old ones
  ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))

- Patching failing test ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))

### Features

- **tuning**: Add launcher functionality to TuneCavity
  ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))

### Refactoring

- **tuning**: Make park position dynamic based on cavity type
  ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))

- **tuning**: Update TuneStepper for launcher integration
  ([#179](https://github.com/slaclab/sc_linac_physics/pull/179),
  [`ef8b42c`](https://github.com/slaclab/sc_linac_physics/commit/ef8b42c24843afdc9916845fe7cbefd702268777))


## v7.3.0 (2025-12-08)

### Features

- **simulation**: Add launcher PV support to simulation services
  ([#183](https://github.com/slaclab/sc_linac_physics/pull/183),
  [`29542c7`](https://github.com/slaclab/sc_linac_physics/commit/29542c7d41bbbd8e897b9d0d14fe8dc7847ac1a7))


## v7.2.0 (2025-12-08)

### Features

- **tuning**: Add rack cold launcher script
  ([#180](https://github.com/slaclab/sc_linac_physics/pull/180),
  [`632bc24`](https://github.com/slaclab/sc_linac_physics/commit/632bc244872111776c48b0f23f4ae88a52ea3e6d))


## v7.1.0 (2025-12-08)

### Chores

- Adding new features instead of replacing old ones
  ([#178](https://github.com/slaclab/sc_linac_physics/pull/178),
  [`b752b05`](https://github.com/slaclab/sc_linac_physics/commit/b752b052658bc3e5a345c0f231fb15d103afb286))

- Patching failing test ([#178](https://github.com/slaclab/sc_linac_physics/pull/178),
  [`b752b05`](https://github.com/slaclab/sc_linac_physics/commit/b752b052658bc3e5a345c0f231fb15d103afb286))

### Features

- **tuning**: Add launcher functionality to TuneCavity
  ([#178](https://github.com/slaclab/sc_linac_physics/pull/178),
  [`b752b05`](https://github.com/slaclab/sc_linac_physics/commit/b752b052658bc3e5a345c0f231fb15d103afb286))

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#178](https://github.com/slaclab/sc_linac_physics/pull/178),
  [`b752b05`](https://github.com/slaclab/sc_linac_physics/commit/b752b052658bc3e5a345c0f231fb15d103afb286))


## v7.0.0 (2025-12-06)

### Chores

- Adding new features instead of replacing old ones
  ([#177](https://github.com/slaclab/sc_linac_physics/pull/177),
  [`ad9a9d8`](https://github.com/slaclab/sc_linac_physics/commit/ad9a9d8111c4ff1cc7f2f6a49ac65d05087d07d8))

- Adding new features instead of replacing old ones
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- Patching failing import ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- Patching failing test ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

### Features

- **tuning**: Add structured logging to cavity and cm cold launchers
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- **tuning**: Add structured logging to cavity cold launcher
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- **tuning**: Add structured logging to cryomodule cold launcher
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#177](https://github.com/slaclab/sc_linac_physics/pull/177),
  [`ad9a9d8`](https://github.com/slaclab/sc_linac_physics/commit/ad9a9d8111c4ff1cc7f2f6a49ac65d05087d07d8))

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

- **tuning**: Add TuneRack class for launcher integration
  ([#177](https://github.com/slaclab/sc_linac_physics/pull/177),
  [`ad9a9d8`](https://github.com/slaclab/sc_linac_physics/commit/ad9a9d8111c4ff1cc7f2f6a49ac65d05087d07d8))

- **tuning**: Adding support for tune racks in tuning gui
  ([#177](https://github.com/slaclab/sc_linac_physics/pull/177),
  [`ad9a9d8`](https://github.com/slaclab/sc_linac_physics/commit/ad9a9d8111c4ff1cc7f2f6a49ac65d05087d07d8))

### Refactoring

- **tuning**: Rename launcher files from detune to cold
  ([#176](https://github.com/slaclab/sc_linac_physics/pull/176),
  [`c464929`](https://github.com/slaclab/sc_linac_physics/commit/c464929ed2e1b36fe8738489192769f47d52d5d9))

### Breaking Changes

- **tuning**: Entry point names remain the same (sc-cold-cav, etc.) but internal module paths have
  changed. Direct imports will need updating.


## v6.1.0 (2025-12-05)

### Chores

- Adding new features instead of replacing old ones
  ([#175](https://github.com/slaclab/sc_linac_physics/pull/175),
  [`08377d2`](https://github.com/slaclab/sc_linac_physics/commit/08377d2d8d38bd70faa175f6bb2c0127cd4def0a))

### Features

- **tuning**: Add tune_utils infrastructure for launcher scripts
  ([#175](https://github.com/slaclab/sc_linac_physics/pull/175),
  [`08377d2`](https://github.com/slaclab/sc_linac_physics/commit/08377d2d8d38bd70faa175f6bb2c0127cd4def0a))


## v6.0.1 (2025-12-05)

### Bug Fixes

- **microphonics**: Emit configChanged on decimation change
  ([#164](https://github.com/slaclab/sc_linac_physics/pull/164),
  [`f1a6514`](https://github.com/slaclab/sc_linac_physics/commit/f1a6514034a472fc186e0f6562037c09fb67e00b))

### Refactoring

- Improve QuenchCavity logger context with instance identification
  ([#170](https://github.com/slaclab/sc_linac_physics/pull/170),
  [`8a93365`](https://github.com/slaclab/sc_linac_physics/commit/8a93365b3910a261cff3e12b21ffb4150c72d858))

- **microphonics**: Clean up console logging noise
  ([#164](https://github.com/slaclab/sc_linac_physics/pull/164),
  [`f1a6514`](https://github.com/slaclab/sc_linac_physics/commit/f1a6514034a472fc186e0f6562037c09fb67e00b))

- **microphonics**: Remove debug print statements from console output
  ([#164](https://github.com/slaclab/sc_linac_physics/pull/164),
  [`f1a6514`](https://github.com/slaclab/sc_linac_physics/commit/f1a6514034a472fc186e0f6562037c09fb67e00b))


## v6.0.0 (2025-12-05)

### Chores

- Patching failing import ([#174](https://github.com/slaclab/sc_linac_physics/pull/174),
  [`bd5bedf`](https://github.com/slaclab/sc_linac_physics/commit/bd5bedfb438fdad70b2a483359aa2eed407d39a7))

- Patching failing test ([#174](https://github.com/slaclab/sc_linac_physics/pull/174),
  [`bd5bedf`](https://github.com/slaclab/sc_linac_physics/commit/bd5bedfb438fdad70b2a483359aa2eed407d39a7))

### Refactoring

- **tuning**: Rename launcher files from detune to cold
  ([#174](https://github.com/slaclab/sc_linac_physics/pull/174),
  [`bd5bedf`](https://github.com/slaclab/sc_linac_physics/commit/bd5bedfb438fdad70b2a483359aa2eed407d39a7))

- **tuning**: Rename launcher files: detune → cold
  ([#174](https://github.com/slaclab/sc_linac_physics/pull/174),
  [`bd5bedf`](https://github.com/slaclab/sc_linac_physics/commit/bd5bedfb438fdad70b2a483359aa2eed407d39a7))


## v5.2.0 (2025-12-05)

### Features

- **cavity**: Enhance logging with structured extra_data
  ([#181](https://github.com/slaclab/sc_linac_physics/pull/181),
  [`05b166b`](https://github.com/slaclab/sc_linac_physics/commit/05b166b84618e2d8e18da82dd3bcb1fc891e078b))


## v5.1.5 (2025-12-04)

### Chores

- Patching mock pv ([#173](https://github.com/slaclab/sc_linac_physics/pull/173),
  [`a319e7e`](https://github.com/slaclab/sc_linac_physics/commit/a319e7edd3738de116722a0b2b9c1c9ace1119ad))

### Refactoring

- Restructure EPICS utils into modular package
  ([#173](https://github.com/slaclab/sc_linac_physics/pull/173),
  [`a319e7e`](https://github.com/slaclab/sc_linac_physics/commit/a319e7edd3738de116722a0b2b9c1c9ace1119ad))

### Testing

- **epics**: Increase PV class test coverage to 95%
  ([#173](https://github.com/slaclab/sc_linac_physics/pull/173),
  [`a319e7e`](https://github.com/slaclab/sc_linac_physics/commit/a319e7edd3738de116722a0b2b9c1c9ace1119ad))

- **utils/epics**: Comprehensive coverage for PV class operations
  ([#173](https://github.com/slaclab/sc_linac_physics/pull/173),
  [`a319e7e`](https://github.com/slaclab/sc_linac_physics/commit/a319e7edd3738de116722a0b2b9c1c9ace1119ad))


## v5.1.4 (2025-12-04)

### Chores

- Patching mock pv ([#172](https://github.com/slaclab/sc_linac_physics/pull/172),
  [`3b2a790`](https://github.com/slaclab/sc_linac_physics/commit/3b2a79088694e50e08f83fd31676f8ed172f677a))

### Refactoring

- Modularize EPICS utilities into organized package structure
  ([#172](https://github.com/slaclab/sc_linac_physics/pull/172),
  [`3b2a790`](https://github.com/slaclab/sc_linac_physics/commit/3b2a79088694e50e08f83fd31676f8ed172f677a))

- Restructure EPICS utils into modular package
  ([#172](https://github.com/slaclab/sc_linac_physics/pull/172),
  [`3b2a790`](https://github.com/slaclab/sc_linac_physics/commit/3b2a79088694e50e08f83fd31676f8ed172f677a))


## v5.1.3 (2025-12-03)

### Bug Fixes

- **test**: Use monkeypatch instead of pytest-mock
  ([#169](https://github.com/slaclab/sc_linac_physics/pull/169),
  [`5b9e74a`](https://github.com/slaclab/sc_linac_physics/commit/5b9e74a1ce4f597ee8c05b582a8a6d9b909321b3))

### Testing

- **microphonics**: Add unit tests for components module
  ([#169](https://github.com/slaclab/sc_linac_physics/pull/169),
  [`5b9e74a`](https://github.com/slaclab/sc_linac_physics/commit/5b9e74a1ce4f597ee8c05b582a8a6d9b909321b3))


## v5.1.2 (2025-11-25)

### Bug Fixes

- Skip chmod on directories/files not owned by current user
  ([#168](https://github.com/slaclab/sc_linac_physics/pull/168),
  [`702fe0b`](https://github.com/slaclab/sc_linac_physics/commit/702fe0b1b52165241d88c463ae44174e16759fbf))

### Chores

- Patching failing tests ([#167](https://github.com/slaclab/sc_linac_physics/pull/167),
  [`b1fb425`](https://github.com/slaclab/sc_linac_physics/commit/b1fb425234db9e01275e7c952f12cdf25e8aab58))

### Performance Improvements

- **cavity**: Make PV put operations non-blocking
  ([#167](https://github.com/slaclab/sc_linac_physics/pull/167),
  [`b1fb425`](https://github.com/slaclab/sc_linac_physics/commit/b1fb425234db9e01275e7c952f12cdf25e8aab58))

### Refactoring

- Improve logging utility performance and type safety
  ([#168](https://github.com/slaclab/sc_linac_physics/pull/168),
  [`702fe0b`](https://github.com/slaclab/sc_linac_physics/commit/702fe0b1b52165241d88c463ae44174e16759fbf))

- **logging**: Optimize logger utility with type safety and permission handling
  ([#168](https://github.com/slaclab/sc_linac_physics/pull/168),
  [`702fe0b`](https://github.com/slaclab/sc_linac_physics/commit/702fe0b1b52165241d88c463ae44174e16759fbf))


## v5.1.1 (2025-11-25)

### Bug Fixes

- **epics**: Add connection retry logic and thread safety improvements
  ([#165](https://github.com/slaclab/sc_linac_physics/pull/165),
  [`384dd9a`](https://github.com/slaclab/sc_linac_physics/commit/384dd9a147b68a8b563f85d66037d937f2c56e1c))

### Chores

- Updating sc_linac tests with new PV flags
  ([#165](https://github.com/slaclab/sc_linac_physics/pull/165),
  [`384dd9a`](https://github.com/slaclab/sc_linac_physics/commit/384dd9a147b68a8b563f85d66037d937f2c56e1c))


## v5.1.0 (2025-11-24)

### Bug Fixes

- Handle race conditions when acquisition fails
  ([#158](https://github.com/slaclab/sc_linac_physics/pull/158),
  [`3a20d83`](https://github.com/slaclab/sc_linac_physics/commit/3a20d836109aebdfb17926c700bef8be6cb90bd2))

- **microphonics**: Fix autoRangeEnabled error in plots
  ([#158](https://github.com/slaclab/sc_linac_physics/pull/158),
  [`3a20d83`](https://github.com/slaclab/sc_linac_physics/commit/3a20d836109aebdfb17926c700bef8be6cb90bd2))

- **microphonics**: Fix errors when stopping data acquisition
  ([#158](https://github.com/slaclab/sc_linac_physics/pull/158),
  [`3a20d83`](https://github.com/slaclab/sc_linac_physics/commit/3a20d836109aebdfb17926c700bef8be6cb90bd2))

### Features

- **microphonics**: Add time-based progress estimation for data acquisition
  ([#158](https://github.com/slaclab/sc_linac_physics/pull/158),
  [`3a20d83`](https://github.com/slaclab/sc_linac_physics/commit/3a20d836109aebdfb17926c700bef8be6cb90bd2))


## v5.0.0 (2025-11-24)

### Bug Fixes

- Removing unused flag from pv object put call
  ([#153](https://github.com/slaclab/sc_linac_physics/pull/153),
  [`928b85f`](https://github.com/slaclab/sc_linac_physics/commit/928b85f00ccc77ddd869a79268b3eefa3bc4e66f))

### Refactoring

- Migrate PV wrapper from lcls_tools to internal implementation
  ([#153](https://github.com/slaclab/sc_linac_physics/pull/153),
  [`928b85f`](https://github.com/slaclab/sc_linac_physics/commit/928b85f00ccc77ddd869a79268b3eefa3bc4e66f))

- **epics**: Implement lazy PV initialization and improve robustness
  ([#153](https://github.com/slaclab/sc_linac_physics/pull/153),
  [`928b85f`](https://github.com/slaclab/sc_linac_physics/commit/928b85f00ccc77ddd869a79268b3eefa3bc4e66f))

- **test**: Prevent log file creation during tests
  ([#153](https://github.com/slaclab/sc_linac_physics/pull/153),
  [`928b85f`](https://github.com/slaclab/sc_linac_physics/commit/928b85f00ccc77ddd869a79268b3eefa3bc4e66f))

### Testing

- **sel-phase-optimizer**: Fix flaky tests and improve determinism
  ([#153](https://github.com/slaclab/sc_linac_physics/pull/153),
  [`928b85f`](https://github.com/slaclab/sc_linac_physics/commit/928b85f00ccc77ddd869a79268b3eefa3bc4e66f))


## v4.2.0 (2025-11-21)

### Bug Fixes

- **logger**: Set proper file permissions for log files and directories
  ([#163](https://github.com/slaclab/sc_linac_physics/pull/163),
  [`06bff30`](https://github.com/slaclab/sc_linac_physics/commit/06bff30c32edbfe9f0da9ea2930eacaf9ad70493))

### Features

- **logging**: Add automatic retry for failed file handler creation
  ([#163](https://github.com/slaclab/sc_linac_physics/pull/163),
  [`06bff30`](https://github.com/slaclab/sc_linac_physics/commit/06bff30c32edbfe9f0da9ea2930eacaf9ad70493))


## v4.1.0 (2025-11-20)

### Features

- **logging**: Add automatic retry for failed file handler creation
  ([#162](https://github.com/slaclab/sc_linac_physics/pull/162),
  [`b5492da`](https://github.com/slaclab/sc_linac_physics/commit/b5492da8281eea29bf5b77d9dc504ab41771af55))


## v4.0.2 (2025-11-20)

### Bug Fixes

- **launcher**: Set current_file on main window for Python displays
  ([#160](https://github.com/slaclab/sc_linac_physics/pull/160),
  [`0fa8e10`](https://github.com/slaclab/sc_linac_physics/commit/0fa8e1034cf28c8c7c69cae4eb4192c0d2e6e60b))

- **logger**: Handle permission errors gracefully with console-only fallback
  ([#161](https://github.com/slaclab/sc_linac_physics/pull/161),
  [`89383ed`](https://github.com/slaclab/sc_linac_physics/commit/89383edfa68f340662c30996f9a8f7935ca45525))

- **srfhome**: Make ui_filename a method instead of attribute
  ([#160](https://github.com/slaclab/sc_linac_physics/pull/160),
  [`0fa8e10`](https://github.com/slaclab/sc_linac_physics/commit/0fa8e1034cf28c8c7c69cae4eb4192c0d2e6e60b))

- **srfhome**: Set ui_filename to resolve PyDMRelatedDisplayButton parent path error
  ([#160](https://github.com/slaclab/sc_linac_physics/pull/160),
  [`0fa8e10`](https://github.com/slaclab/sc_linac_physics/commit/0fa8e1034cf28c8c7c69cae4eb4192c0d2e6e60b))


## v4.0.1 (2025-11-20)

### Bug Fixes

- **srfhome**: Make ui_filename a method instead of attribute
  ([#159](https://github.com/slaclab/sc_linac_physics/pull/159),
  [`8257240`](https://github.com/slaclab/sc_linac_physics/commit/825724004b93f9c2808fa014a0946869228a77e0))

- **srfhome**: Set ui_filename to resolve PyDMRelatedDisplayButton parent path error
  ([#159](https://github.com/slaclab/sc_linac_physics/pull/159),
  [`8257240`](https://github.com/slaclab/sc_linac_physics/commit/825724004b93f9c2808fa014a0946869228a77e0))

- **test**: Prevent permission errors during test collection
  ([#155](https://github.com/slaclab/sc_linac_physics/pull/155),
  [`8857ab7`](https://github.com/slaclab/sc_linac_physics/commit/8857ab789524085bf1118be663b6889d74be32ac))

### Chores

- **ci**: Make Python 3.14 tests non-blocking for releases
  ([`41f277f`](https://github.com/slaclab/sc_linac_physics/commit/41f277f30c1c4a4cf3d6d33c2178f0c9a79649d1))

### Refactoring

- Add rack-level launchers and reorganize launcher architecture
  ([#156](https://github.com/slaclab/sc_linac_physics/pull/156),
  [`bf18dea`](https://github.com/slaclab/sc_linac_physics/commit/bf18dea6aaf0f9d20d4f87a1b9ba058b3a6c9494))

- **test**: Reorganize conftest.py for better maintainability
  ([#155](https://github.com/slaclab/sc_linac_physics/pull/155),
  [`8857ab7`](https://github.com/slaclab/sc_linac_physics/commit/8857ab789524085bf1118be663b6889d74be32ac))

- **utils**: Add rack-level launchers and reorganize launcher architecture
  ([#156](https://github.com/slaclab/sc_linac_physics/pull/156),
  [`bf18dea`](https://github.com/slaclab/sc_linac_physics/commit/bf18dea6aaf0f9d20d4f87a1b9ba058b3a6c9494))

### Testing

- Add comprehensive test coverage for q0, quench processing, and tuning applications
  ([#154](https://github.com/slaclab/sc_linac_physics/pull/154),
  [`e7fa22c`](https://github.com/slaclab/sc_linac_physics/commit/e7fa22ca253fdb910c44a1cd03200a5db28ca710))

- **quench_cavity**: Fix PV access in check_abort uncaught quench test
  ([#154](https://github.com/slaclab/sc_linac_physics/pull/154),
  [`e7fa22c`](https://github.com/slaclab/sc_linac_physics/commit/e7fa22ca253fdb910c44a1cd03200a5db28ca710))

- **simulation**: Add SCLinacPhysicsService test suite
  ([#156](https://github.com/slaclab/sc_linac_physics/pull/156),
  [`bf18dea`](https://github.com/slaclab/sc_linac_physics/commit/bf18dea6aaf0f9d20d4f87a1b9ba058b3a6c9494))


## v4.0.0 (2025-11-19)

### Features

- Add structured logging to cavity operations and setup scripts
  ([#152](https://github.com/slaclab/sc_linac_physics/pull/152),
  [`f2d920f`](https://github.com/slaclab/sc_linac_physics/commit/f2d920f81c8e42874d9b11fcbd330a50e35a73c2))

### Refactoring

- **quench**: Consolidate logging to QuenchCavity level
  ([#152](https://github.com/slaclab/sc_linac_physics/pull/152),
  [`f2d920f`](https://github.com/slaclab/sc_linac_physics/commit/f2d920f81c8e42874d9b11fcbd330a50e35a73c2))

### Testing

- Add logger mocking to prevent file creation
  ([#152](https://github.com/slaclab/sc_linac_physics/pull/152),
  [`f2d920f`](https://github.com/slaclab/sc_linac_physics/commit/f2d920f81c8e42874d9b11fcbd330a50e35a73c2))

### Breaking Changes

- **quench**: QuenchCryomodule class removed


## v3.2.0 (2025-11-18)

### Bug Fixes

- **tests**: Patch failing test ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))

### Build System

- **pyproject**: Add detune launcher CLI commands
  ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))

### Chores

- **tuning**: Add TUNE_MACHINE singleton for reusability
  ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))

### Features

- **launcher**: Add hierarchical abort system and multi-launcher support
  ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))

- **simulation**: Add hierarchical abort system and multi-launcher support
  ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))

### Refactoring

- **simulation**: Restructure main service into modular components
  ([#149](https://github.com/slaclab/sc_linac_physics/pull/149),
  [`bd90fbe`](https://github.com/slaclab/sc_linac_physics/commit/bd90fbecabe9d8cf31448cef1c412e96813e8f41))


## v3.1.0 (2025-11-18)

### Features

- **microphonics**: Add time-based progress estimation for data acquisition
  ([#151](https://github.com/slaclab/sc_linac_physics/pull/151),
  [`5d9d003`](https://github.com/slaclab/sc_linac_physics/commit/5d9d0033fb65a7f12e90a56e32b709714a288992))


## v3.0.3 (2025-11-12)

### Chores

- Patching tests ([#147](https://github.com/slaclab/sc_linac_physics/pull/147),
  [`6fae9eb`](https://github.com/slaclab/sc_linac_physics/commit/6fae9eb4ef502f0eb2457e05ba3320cd0c46471f))

### Refactoring

- **quench**: Replace print statements with structured logging
  ([#147](https://github.com/slaclab/sc_linac_physics/pull/147),
  [`6fae9eb`](https://github.com/slaclab/sc_linac_physics/commit/6fae9eb4ef502f0eb2457e05ba3320cd0c46471f))


## v3.0.2 (2025-11-12)

### Bug Fixes

- **build**: Resolve packaging warnings and deprecated license format
  ([#148](https://github.com/slaclab/sc_linac_physics/pull/148),
  [`12c6df4`](https://github.com/slaclab/sc_linac_physics/commit/12c6df470ddd3d170cbf6c74e692fce55b25c6ab))


## v3.0.1 (2025-11-12)

### Bug Fixes

- **ci**: Prevent release job from hanging when no version is created
  ([`553af91`](https://github.com/slaclab/sc_linac_physics/commit/553af91845a602742fc4931c7f4cd4d732fac12f))


## v3.0.0 (2025-11-10)

### Refactoring

- Delete setup_linac_object.py ([#144](https://github.com/slaclab/sc_linac_physics/pull/144),
  [`6c8e0e6`](https://github.com/slaclab/sc_linac_physics/commit/6c8e0e675bc128e047bc5852b61826a0d638c9c9))

- Extract common launcher functionality to base classes
  ([#144](https://github.com/slaclab/sc_linac_physics/pull/144),
  [`6c8e0e6`](https://github.com/slaclab/sc_linac_physics/commit/6c8e0e675bc128e047bc5852b61826a0d638c9c9))

- Remove unused AutoLinacObject class ([#144](https://github.com/slaclab/sc_linac_physics/pull/144),
  [`6c8e0e6`](https://github.com/slaclab/sc_linac_physics/commit/6c8e0e675bc128e047bc5852b61826a0d638c9c9))


## v2.2.1 (2025-11-10)

### Chores

- Patching tests ([#143](https://github.com/slaclab/sc_linac_physics/pull/143),
  [`e93fb99`](https://github.com/slaclab/sc_linac_physics/commit/e93fb993de3d3045445f6d838acc21534a7c4dc6))

### Refactoring

- **simulation**: Remove deprecated auto_setup_service module
  ([#143](https://github.com/slaclab/sc_linac_physics/pull/143),
  [`e93fb99`](https://github.com/slaclab/sc_linac_physics/commit/e93fb993de3d3045445f6d838acc21534a7c4dc6))

- **simulation**: Rename launcher services and add Off groups
  ([#143](https://github.com/slaclab/sc_linac_physics/pull/143),
  [`e93fb99`](https://github.com/slaclab/sc_linac_physics/commit/e93fb993de3d3045445f6d838acc21534a7c4dc6))


## v2.2.0 (2025-11-06)

### Features

- **cryo_signals**: Add linac-wide cryomodule monitoring display
  ([#141](https://github.com/slaclab/sc_linac_physics/pull/141),
  [`f90b754`](https://github.com/slaclab/sc_linac_physics/commit/f90b754fd1b46af8db171cc179c3320d7e64fa2b))


## v2.1.0 (2025-11-06)

### Bug Fixes

- **tests**: Correct plot widget attribute name in tests
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

### Code Style

- **displays**: Set window title for plot display
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

### Features

- Add Y-axis range control dialog ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

- **displays**: Add hierarchical PV time plot selector
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

- **displays**: Add hierarchical PV time plot utility
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

- **displays**: Implement multi-axis archiver plot with grouped PVs
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

### Refactoring

- **displays**: Improve action button placement
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))

### Testing

- **displays**: Add plot display and utils test suite
  ([#140](https://github.com/slaclab/sc_linac_physics/pull/140),
  [`33fbcf0`](https://github.com/slaclab/sc_linac_physics/commit/33fbcf0614b4918f487d350faeaa934bc9ad141e))


## v2.0.2 (2025-10-29)

### Bug Fixes

- Prevent PyDM connection errors in cavity display tests
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

- **cavity-display**: Ignore Qt signal args in button handler
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

- **test**: Disable PyDM data plugins to prevent connection errors
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

- **tests**: Prevent module import side effects in cavity display test
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

### Refactoring

- Reorganize CLI structure and improve testability
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

### Testing

- Fix launcher tests to prevent PyDM widget instantiation
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))

- Improve CLI launcher test coverage and add integration tests
  ([#138](https://github.com/slaclab/sc_linac_physics/pull/138),
  [`5d55a24`](https://github.com/slaclab/sc_linac_physics/commit/5d55a243c93df418ea5cb7e06f77b4f737ab1037))


## v2.0.1 (2025-10-28)

### Refactoring

- Restructure CLI and improve watcher script management
  ([#137](https://github.com/slaclab/sc_linac_physics/pull/137),
  [`c870ac4`](https://github.com/slaclab/sc_linac_physics/commit/c870ac4516e8d4264a44307320b8dbdd396120cb))


## v2.0.0 (2025-10-24)

### Build System

- Configure package manifest and pre-commit hooks
  ([#135](https://github.com/slaclab/sc_linac_physics/pull/135),
  [`674569e`](https://github.com/slaclab/sc_linac_physics/commit/674569e68f7aa5dac490453435153ed71c8e09be))

### Continuous Integration

- Add package verification to release and CI workflows
  ([#135](https://github.com/slaclab/sc_linac_physics/pull/135),
  [`674569e`](https://github.com/slaclab/sc_linac_physics/commit/674569e68f7aa5dac490453435153ed71c8e09be))

- Add Python 3.14 as experimental test target
  ([#135](https://github.com/slaclab/sc_linac_physics/pull/135),
  [`674569e`](https://github.com/slaclab/sc_linac_physics/commit/674569e68f7aa5dac490453435153ed71c8e09be))

- Add Python 3.14 as experimental test target
  ([#134](https://github.com/slaclab/sc_linac_physics/pull/134),
  [`e066af6`](https://github.com/slaclab/sc_linac_physics/commit/e066af6b37655de22d814a0d35226f0f13d7c277))

### Features

- **cli**: Add hierarchical setup commands and streamline script names
  ([#136](https://github.com/slaclab/sc_linac_physics/pull/136),
  [`6f1f49c`](https://github.com/slaclab/sc_linac_physics/commit/6f1f49cc85715f3a96d9e7b29a8e46de99fe8130))

### Refactoring

- **sim**: Use CLI commands instead of direct script paths
  ([#136](https://github.com/slaclab/sc_linac_physics/pull/136),
  [`6f1f49c`](https://github.com/slaclab/sc_linac_physics/commit/6f1f49cc85715f3a96d9e7b29a8e46de99fe8130))

### Breaking Changes

- **cli**: Script names have changed from sc-linac-* to sc-* format. Update any automation or
  documentation that references the old command names."


## v1.4.4 (2025-10-22)

### Bug Fixes

- Include CSV files in package distribution
  ([#133](https://github.com/slaclab/sc_linac_physics/pull/133),
  [`c2228ee`](https://github.com/slaclab/sc_linac_physics/commit/c2228ee8715439d007688b9c926affee100c6088))

- Include nested display files in package data
  ([#133](https://github.com/slaclab/sc_linac_physics/pull/133),
  [`c2228ee`](https://github.com/slaclab/sc_linac_physics/commit/c2228ee8715439d007688b9c926affee100c6088))


## v1.4.3 (2025-10-22)

### Bug Fixes

- Include CSV files in package distribution
  ([#132](https://github.com/slaclab/sc_linac_physics/pull/132),
  [`f2dd422`](https://github.com/slaclab/sc_linac_physics/commit/f2dd422dbb2f81489d37bd95d1be63d674efc410))


## v1.4.2 (2025-10-22)

### Refactoring

- **cli**: Auto-discover launchers with decorators
  ([#131](https://github.com/slaclab/sc_linac_physics/pull/131),
  [`1057aca`](https://github.com/slaclab/sc_linac_physics/commit/1057aca637ab2f46d36d39cf6bbae7e12510f26c))

- **tests**: Improve CLI test structure and organization
  ([#131](https://github.com/slaclab/sc_linac_physics/pull/131),
  [`1057aca`](https://github.com/slaclab/sc_linac_physics/commit/1057aca637ab2f46d36d39cf6bbae7e12510f26c))


## v1.4.1 (2025-10-21)

### Refactoring

- Consolidate imports to use local linac_utils
  ([#130](https://github.com/slaclab/sc_linac_physics/pull/130),
  [`11ad3c8`](https://github.com/slaclab/sc_linac_physics/commit/11ad3c8a656f604425ef92b42e0063a175811b44))


## v1.4.0 (2025-10-20)

### Bug Fixes

- Use property setter for chirp frequency assignment
  ([#129](https://github.com/slaclab/sc_linac_physics/pull/129),
  [`1bc129f`](https://github.com/slaclab/sc_linac_physics/commit/1bc129fa2513cb1144973e39b463dacc592c9ce4))

### Chores

- Resolved linting errors from last push
  ([#129](https://github.com/slaclab/sc_linac_physics/pull/129),
  [`1bc129f`](https://github.com/slaclab/sc_linac_physics/commit/1bc129fa2513cb1144973e39b463dacc592c9ce4))

### Features

- Simplify cavity tuning with chirp preset button
  ([#129](https://github.com/slaclab/sc_linac_physics/pull/129),
  [`1bc129f`](https://github.com/slaclab/sc_linac_physics/commit/1bc129fa2513cb1144973e39b463dacc592c9ce4))


## v1.3.0 (2025-10-17)

### Code Style

- Apply black formatting ([#128](https://github.com/slaclab/sc_linac_physics/pull/128),
  [`2335d55`](https://github.com/slaclab/sc_linac_physics/commit/2335d555b76e02d4c753af65baf661eaab050615))

- Reformat with black line-length=80 ([#128](https://github.com/slaclab/sc_linac_physics/pull/128),
  [`2335d55`](https://github.com/slaclab/sc_linac_physics/commit/2335d555b76e02d4c753af65baf661eaab050615))

### Features

- **cli**: Add microphonics application launcher
  ([#127](https://github.com/slaclab/sc_linac_physics/pull/127),
  [`9da8e8e`](https://github.com/slaclab/sc_linac_physics/commit/9da8e8e2604b0fe6a9673eb79594b9568e5995b1))


## v1.2.0 (2025-10-16)

### Bug Fixes

- **microphonics**: Correct variable shadowing in config panel
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

### Documentation

- **readme**: Add CLI usage documentation and examples
  ([`027946f`](https://github.com/slaclab/sc_linac_physics/commit/027946f9ff80f21c73c885a0c957252664cd0467))

### Features

- **tests**: Add TimeSeriesPlot test suite with Python 3.13 compatibility
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

### Refactoring

- **microphonics**: Move application to src layout
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

### Testing

- **async**: Add AsyncDataManager test suite (49/49 passing)
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

- **microphonics**: Add DataAcquisitionManager test suite
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

- **microphonics**: Add file_parser unit tests
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

- **microphonics**: Add main window test coverage
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

- **plots**: Add comprehensive PlotPanel test suite (45/45 passing)
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))

- **plots**: Add comprehensive SpectrogramPlot test suite
  ([#126](https://github.com/slaclab/sc_linac_physics/pull/126),
  [`de18c2f`](https://github.com/slaclab/sc_linac_physics/commit/de18c2f4e11d4e9d90bb2583404255a4543e2316))


## v1.1.0 (2025-10-14)

### Features

- Add CLI launchers for PyDM displays and applications
  ([#125](https://github.com/slaclab/sc_linac_physics/pull/125),
  [`8afe31c`](https://github.com/slaclab/sc_linac_physics/commit/8afe31c3b5aab85d65e0cad6d7687bfcdb96599f))

### Testing

- **cli**: Add comprehensive test suite for CLI module
  ([#125](https://github.com/slaclab/sc_linac_physics/pull/125),
  [`8afe31c`](https://github.com/slaclab/sc_linac_physics/commit/8afe31c3b5aab85d65e0cad6d7687bfcdb96599f))


## v1.0.0 (2025-10-14)

### Bug Fixes

- Resolve flake8 linting error from last push
  ([`d0c3bfa`](https://github.com/slaclab/sc_linac_physics/commit/d0c3bfa2f59d370ec6d2e64626d7ce46820136aa))

- **auto-setup**: Improve abort handling in cavity characterization
  ([#121](https://github.com/slaclab/sc_linac_physics/pull/121),
  [`51cbafc`](https://github.com/slaclab/sc_linac_physics/commit/51cbafcae9d702f7a7228774608ccac1aadf7661))

### Build System

- Adding pytest-asyncio to toml ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Setup semantic-release with version tracking
  ([#124](https://github.com/slaclab/sc_linac_physics/pull/124),
  [`e512cc7`](https://github.com/slaclab/sc_linac_physics/commit/e512cc7c661d73d0f935a1b6bed422170952e130))

- Setup semantic-release with version tracking
  ([#123](https://github.com/slaclab/sc_linac_physics/pull/123),
  [`6ee82d4`](https://github.com/slaclab/sc_linac_physics/commit/6ee82d4fed5819777da19b2cf90efeaa3b5cea12))

- Setup semantic-release with version tracking
  ([#122](https://github.com/slaclab/sc_linac_physics/pull/122),
  [`eda506e`](https://github.com/slaclab/sc_linac_physics/commit/eda506ea0d0e0ccfbd09027773815c7a1fdda929))

- **release**: Configure semantic-release in pyproject and add GitHub Actions release workflow
  ([#116](https://github.com/slaclab/sc_linac_physics/pull/116),
  [`810f4a8`](https://github.com/slaclab/sc_linac_physics/commit/810f4a87b26832ec13e3fe036243f4b3d2bfe6a0))

### Chores

- Added a change to make_rainbow function in qt.py to prevent duplicate color
  ([`d0c3bfa`](https://github.com/slaclab/sc_linac_physics/commit/d0c3bfa2f59d370ec6d2e64626d7ce46820136aa))

- Added q0 gui tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Cleaning up q0 test file ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Fixing flake8 errors ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Fixing flake8 issues ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Patching sel cavity tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Patching tests that were leaking files
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Pushing changes to qt.py in utils file
  ([#120](https://github.com/slaclab/sc_linac_physics/pull/120),
  [`13a9b0c`](https://github.com/slaclab/sc_linac_physics/commit/13a9b0ca5a42e12a87f5422fb66335c5c1b39519))

- Refactored quench worker file ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Remove commit-parser flag from pyproject.toml
  ([`bb7d986`](https://github.com/slaclab/sc_linac_physics/commit/bb7d9862a3ed6227fcc06a2f69b0976a706d5eae))

- Remove unnecessary statement ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Trying to patch quench gui tests so that they pass locally
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

### Code Style

- **tuning_gui**: Update detune and cold labels to same color
  ([`d0c3bfa`](https://github.com/slaclab/sc_linac_physics/commit/d0c3bfa2f59d370ec6d2e64626d7ce46820136aa))

### Continuous Integration

- Configure git credentials for semantic-release
  ([`1c31bed`](https://github.com/slaclab/sc_linac_physics/commit/1c31bed66a289420d9f6580c73a7a9e551b112ec))

- Improve release workflow with debug output
  ([#124](https://github.com/slaclab/sc_linac_physics/pull/124),
  [`e512cc7`](https://github.com/slaclab/sc_linac_physics/commit/e512cc7c661d73d0f935a1b6bed422170952e130))

- Improve release workflow with debug output
  ([#123](https://github.com/slaclab/sc_linac_physics/pull/123),
  [`6ee82d4`](https://github.com/slaclab/sc_linac_physics/commit/6ee82d4fed5819777da19b2cf90efeaa3b5cea12))

- Patch semantic-release verbose flags and run tests only on pull requests
  ([#124](https://github.com/slaclab/sc_linac_physics/pull/124),
  [`e512cc7`](https://github.com/slaclab/sc_linac_physics/commit/e512cc7c661d73d0f935a1b6bed422170952e130))

- Remove invalid verbose flags from semantic-release
  ([`aafff28`](https://github.com/slaclab/sc_linac_physics/commit/aafff28aa035fd894223bf16d7d888c782bd8b2c))

- Run tests only on pull requests ([#124](https://github.com/slaclab/sc_linac_physics/pull/124),
  [`e512cc7`](https://github.com/slaclab/sc_linac_physics/commit/e512cc7c661d73d0f935a1b6bed422170952e130))

- Simplify semantic-release verbose flags
  ([#124](https://github.com/slaclab/sc_linac_physics/pull/124),
  [`e512cc7`](https://github.com/slaclab/sc_linac_physics/commit/e512cc7c661d73d0f935a1b6bed422170952e130))

- Use PAT for semantic-release to bypass branch protection
  ([`278e10d`](https://github.com/slaclab/sc_linac_physics/commit/278e10d9f34684d36907f21a1d93a57a04c24be4))

### Documentation

- Patching links in readme ([#116](https://github.com/slaclab/sc_linac_physics/pull/116),
  [`810f4a8`](https://github.com/slaclab/sc_linac_physics/commit/810f4a87b26832ec13e3fe036243f4b3d2bfe6a0))

- Reformatting badges in readme ([#116](https://github.com/slaclab/sc_linac_physics/pull/116),
  [`810f4a8`](https://github.com/slaclab/sc_linac_physics/commit/810f4a87b26832ec13e3fe036243f4b3d2bfe6a0))

- Update README ([#116](https://github.com/slaclab/sc_linac_physics/pull/116),
  [`810f4a8`](https://github.com/slaclab/sc_linac_physics/commit/810f4a87b26832ec13e3fe036243f4b3d2bfe6a0))

### Testing

- Adding another logic branch ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding auto setup service tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding cavity service tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding q0 rf measurement tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding q0_utils tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding q0cryomodule tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding sc linac physics service tests
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding tests for q0_gui_utils.py ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Adding tuner simulation tests ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Reintroducing minimum required test coverage
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Speeding up sc linac physics service tests
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- Trying to patch 'too many open files' error
  ([#117](https://github.com/slaclab/sc_linac_physics/pull/117),
  [`0010a39`](https://github.com/slaclab/sc_linac_physics/commit/0010a399fa6411ede364196c163fc42a066deb11))

- **abort**: Fix shut_down_with_running_status to verify skip behavior
  ([#121](https://github.com/slaclab/sc_linac_physics/pull/121),
  [`51cbafc`](https://github.com/slaclab/sc_linac_physics/commit/51cbafcae9d702f7a7228774608ccac1aadf7661))

- **auto-setup**: Align test assertions with actual cavity behavior
  ([#121](https://github.com/slaclab/sc_linac_physics/pull/121),
  [`51cbafc`](https://github.com/slaclab/sc_linac_physics/commit/51cbafcae9d702f7a7228774608ccac1aadf7661))


## v0.1.0 (2025-09-23)

- Initial Release
