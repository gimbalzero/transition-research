# transition-research

[![tests](https://github.com/gimbalzero/transition-research/actions/workflows/tests.yml/badge.svg)](https://github.com/gimbalzero/transition-research/actions/workflows/tests.yml)

I am working on these research projects with Claude. Each project is run as a series of small, frozen, audited
experiments under one set of written rules.

| Project | Question | Status |
|---|---|---|
| **turbmom** | Can one physical rule predict how turbulent eddies carry momentum (the velocity profile and drag) in pipes, channels, boundary layers, jets, wakes and mixing layers, from geometry, fluid properties and the driving force alone, with no per-flow tuning? | **Active.** 98 numbered results, each frozen before it was run |
| **hyptran** | Can second-mode transition on hypersonic cones be predicted from the free-stream disturbance environment, without fitting an onset threshold to the case being predicted? | Paused. Works on one tunnel (HWT-8, 0.30 stations RMS); the held-out tunnel (LaRC 20-inch) fails ([details](#hyptran-paused)) |

---

## turbmom: one rule for turbulent momentum transport

### Where it stands

**Wall flows: solved to within a few percent, with one set of constants.** The *stress-length principle* has
five constants, fixed once:

$$\ell = \kappa\, D\, d\, \tau^{p}\,(r/R)^{q}$$

It predicts drag in channels, pipes and open channels to within about 2% of DNS from Re_τ ≈ 200 to 12 000, and
holds on held-out geometries (square ducts, annuli, Couette–Poiseuille families, supersonic channels and pipes).
On every wall flow tested it matches or beats Spalart–Allmaras and k-ω (2006).

![Drag error of the stress-length principle, Spalart–Allmaras and k-ω across five wall flows](reports/figures/turbmom_scorecard.png)

**Free shear: open.** Jets, wakes and mixing layers do not yet follow one rule. The data show why:

- **Spreading rates depend on how the flow started.** The plane-wake spreading rate is 0.072–0.103 across 13 bodies,
  the round wake's 0.27–0.68, and the mixing layer's 0.014–0.022. Targets are therefore ranges, not numbers.
- **The round wake runs on decay, not production** (P/ε 0.09–0.33). Its similarity state amplifies any closure
  constant by ε/P, so its rate needs the inlet intensity as an input (Result 64).
- **Every local eddy-viscosity shape law has been ruled out** (Results 54–59, 62, 63, 65–68), along with whole
  families of transported closures.

**Where the principle can be trusted, and where it cannot:**

![Reliability map: error of the stress-length principle per flow family, constants frozen](reports/figures/turbmom_reliability_map.png)

### The current frontier: the turbulence length scale

Most remaining errors trace back to one quantity, the **dissipation length** Λ = C_D k^1.5/ε. It sets how
far an eddy carries momentum before its energy is dissipated. Recent results measured it directly in DNS energy
budgets instead of assuming it:

| Finding | Number | Source |
|---|---|---|
| Near the wall, Λ follows one log law everywhere | Λ = 2.86 y (k⁺ = 4.17) | D7 |
| The outer cap on Λ is **not universal**. With total k it grows with Re in the channel; with the active energy it is flat at about one half-height, and the pipe sits 30% lower | total k: 0.66 h → 0.85 h (Re_τ 550 → 5200); active: 0.94–1.0 h channel, 0.72 R pipe at Re_τ 1000 | D33–D35, independent DNS check |
| In the boundary layer it does not grow | 0.55–0.57 δ at every Re_τ 360–1990 | D33 |
| In plane Couette flow the tested cap formula **has no finite solution** (strong evidence against that formula there; other outer limits are not ruled out) | Λ/y 4.0–4.5, above the log value everywhere | D34 |
| Every model under-predicts Couette drag | principle −3 to −7%, k-ω −9 to −13%, Spalart–Allmaras −11 to −17% | scorecard |
| Taking Λ from DNS in the energy equation recovers most of the Couette drag deficit | −16.0% → −3.9% (Re_τ 509), −14.8% → −2.9% (Re_τ 989) | R98 |
| Free layers fix Λ relative to their own thickness, each flow at its own value | Λ/T: wake 0.61, mixing layer 0.68, round jet 0.76, plane jet 1.25–1.34 | D30 |

**Result 99 (running)** splits R98's gain into four parts: removing the outer cap, the length excess in the core,
the near-wall length, and the core energy.

---

## How the research is run

**Paper first.** Every proposed law starts as a pen-and-paper derivation from the governing equations, which separates what follows exactly, what is assumed (and why), and what is calibrated. It ends in one frozen prediction for a case that could prove it wrong. Then the test is designed by a *discriminator*,
checked by a *judge* before anyone runs it, run by an isolated worker, and audited by the judge again afterwards.
Nothing counts as established until an independent replay in a fresh checkout reproduces every log.

```mermaid
flowchart TB
    classDef idea fill:#EEF2FF,stroke:#4F46E5,color:#1E1B4B,stroke-width:1.5px
    classDef agent fill:#FFF7ED,stroke:#EA580C,color:#431407,stroke-width:1.5px
    classDef work fill:#ECFDF5,stroke:#059669,color:#022C22,stroke-width:1.5px
    classDef gate fill:#FEF2F2,stroke:#DC2626,color:#450A0A,stroke-width:1.5px
    classDef done fill:#F0F9FF,stroke:#0284C7,color:#082F49,stroke-width:1.5px

    subgraph PAPER["① Paper first"]
      direction LR
      P1["📝 Derivation<br/>exact · assumed · calibrated"]:::idea
      P2["🧮 Check script<br/>algebra + limits"]:::work
      P3{"⚖️ Judge DERIVATION<br/>sound & blind?"}:::gate
      P4["🎯 Frozen prediction<br/>number ± uncertainty"]:::idea
      P1 --> P2 --> P3 --> P4
      P3 -- "unsound" --> P1
    end

    subgraph DESIGN["② Design the test that could break it"]
      direction LR
      D1["🧭 Discriminator<br/>broken assumptions = rivals"]:::agent
      D2["🧊 Reservation RNN.md"]:::idea
      D3{"⚖️ Judge GATE"}:::gate
      D1 --> D2 --> D3
      D3 -- "not testable" --> D2
    end

    subgraph RUN["③ Run, attack, replay"]
      direction LR
      E["🔬 Worker session<br/>DNS / experiment comparison"]:::work
      F{"⚖️ Judge AUDIT"}:::gate
      G["🔁 Fresh replay"]:::work
      H(["✅ survived · main"]):::done
      X["🔎 Which assumption broke?<br/>assumption ledger"]:::agent
      E --> F -- "upheld" --> G --> H
      F -- "prediction failed" --> X
    end

    PAPER ==> DESIGN ==> RUN
    style PAPER fill:#FAFAFB,stroke:#CBD5E1
    style DESIGN fill:#FAFAFB,stroke:#CBD5E1
    style RUN fill:#FAFAFB,stroke:#CBD5E1
```

A failed prediction goes back to step ① with the broken assumption named. It is never patched with a new constant.
Diagnostics (oracle runs, DNS budget reductions) are **assumption tests**: they find which assumption broke, and
never count as evidence for a law.

### One result, end to end

```mermaid
sequenceDiagram
    autonumber
    participant P as 🧑‍✈️ Parent session
    participant X as 🧭 Discriminator
    participant J as ⚖️ Judge
    participant W as 🔬 Worker session
    participant V as 🔁 Verifier
    participant M as 🌳 main

    P->>P: derivation DNN (exact · assumed · calibrated) + check script
    P->>J: DERIVATION DNN
    J-->>P: SOUND + frozen prediction may stand
    P->>X: derivation + its assumptions + what was already seen
    X-->>P: rivals A–S, runs R1–R4, prediction per rival
    P->>M: commit RNN.md reservation (frozen)
    P->>J: GATE RNN.md
    J-->>P: FROZEN WITH LIMITS + may / may-not-claim lists
    P->>W: launch at the frozen SHA (branch research/turbmom-rNN)
    W->>W: build option (default path bit-identical) + test
    W->>W: solve at two grids (agree within 2%)
    W-->>P: verdict + logs pushed to own branch
    P->>J: AUDIT result
    J-->>P: upheld / withdrawn claims
    P->>V: replay every log in a fresh worktree
    V-->>P: OK
    P->>M: merge + verification PASS + calibrate discriminator
    Note over P,M: failed prediction → name the broken assumption → ledger → new derivation
```

### Rules that hold every session

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontSize':'15px','cScale0':'#4F46E5','cScaleLabel0':'#ffffff','cScale1':'#EEF2FF','cScale2':'#ECFDF5','cScale3':'#FFF7ED','cScale4':'#FEF2F2','cScale5':'#F0F9FF','cScale6':'#F8FAFC','cScaleLabel1':'#1E1B4B','cScaleLabel2':'#022C22','cScaleLabel3':'#431407','cScaleLabel4':'#450A0A','cScaleLabel5':'#082F49'}}}%%
mindmap
  root((turbmom<br/>rules))
    Freeze first
      rule, constants and pass criterion committed before any held-out solve
      negative results reported as negative
    One code path
      defaults never change
      new physics behind options
      wall flows bit-identical
    Evidence
      two grids agree within 2%
      every number has a replayable .log
      PROVISIONAL until verification PASS
    Adversaries
      discriminator designs the decisive runs
      judge gates and audits
      baseline rows that k-ω fails must be included
    Data hygiene
      copyrighted PDFs never committed
      downloaded files run isolated
```

---

## The research team

I work with Claude. Claude acts as the parent: it writes derivations, freezes predictions and merges results.
Specialised agents with their own isolated context check that work.

```mermaid
flowchart LR
    classDef me fill:#EEF2FF,stroke:#4F46E5,color:#1E1B4B,stroke-width:1.5px
    classDef agent fill:#FFF7ED,stroke:#EA580C,color:#431407,stroke-width:1.5px
    classDef gate fill:#FEF2F2,stroke:#DC2626,color:#450A0A,stroke-width:1.5px
    classDef work fill:#ECFDF5,stroke:#059669,color:#022C22,stroke-width:1.5px

    ME(["🧑‍🔬 Me<br/>direction & decisions"]):::me
    P["🤖 Claude · parent<br/>derive · freeze · merge"]:::me
    DI["🧭 Discriminator<br/>rival explanations"]:::agent
    JU{{"⚖️ Judge<br/>derivation · gate · audit"}}:::gate
    RS["🔬 Research sessions<br/>one result each"]:::work
    SC["🔍 Screener<br/>quick evidence check"]:::work
    VE["🔁 Verifier<br/>independent replay"]:::work

    ME <--> P
    P --> DI
    P --> JU
    P --> RS
    P --> SC
    P --> VE
```

| Agent | Role | Never does |
|---|---|---|
| `turbmom-discriminator` | DESIGN: lists rival explanations and the smallest runs that separate them. HUNT: searches data for cases where an assumption should fail | run the decisive test; judge |
| `turbmom-judge` | DERIVATION: is the derivation sound and its prediction blind? GATE: is the reservation frozen and testable? AUDIT: is the result wrong or overclaimed? | propose physics or fixes |
| `turbmom-researcher` | runs one assigned result on its own branch | push to main |
| `turbmom-screener` | read-only check of a rule against existing evidence | spend compute on a full run |
| `turbmom-verifier` | independent replay of logs and tests at a pinned commit | edit results |

To start: read [AGENTS.md](AGENTS.md), then [RESTART.md](reports/turbmom_ops/RESTART.md) and the
[orchestration runbook](reports/turbmom_ops/orchestration.md).

### Where things live

| Path | Contents |
|---|---|
| `src/turbmom/` | solvers: the stress-length principle, k–L/k-ω/SA closures, parallel flows (`cpflow.py`), marched boundary layers, similarity free shear, the scorecard |
| `validation/` | one script per result or derivation, each with a committed `.log` that `tools/verify_logs.py` replays |
| `reports/turbmom_results/RNN.md` | each result: reservation frozen first, results appended below it |
| `reports/turbmom_derivations.md` | derivation log (D1–D36) |
| `reports/turbmom_ops/` | restart notes, runbook, verification ledger, judge and discriminator reports |
| `data/` | cited DNS and experimental datasets (CSV + README + generator) |

---

## hyptran (paused)

Research code for predicting second-mode transition on hypersonic cones from a specified
freestream disturbance environment, without fitting an onset threshold to the case being
predicted. See `reports/Oblique noise receptivity plan.md` for the plan and evidence.

**Where it stopped (2026-12-08).** On the HWT-8 tunnel, the chain predicts transition onset to within 0.3–1.2
sensor stations, with nothing fitted to that case. The chain is: receptivity computed from the real nose, then
oblique slow acoustic waves, then PSE growth, then an amplitude criterion. On the held-out LaRC 20-inch tunnel, the
same chain predicts no transition on the cone at all. Matching the data would need 70–1300× more noise energy. The
open question is what the LaRC tunnel's noise is made of and which directions it travels in; the data needed to
answer that were not available. Resume notes: `reports/Hypersonic resume notes.md`.

### Status (step 1: solver verification)

| Component | Check | Result |
|---|---|---|
| Gas model (N2, Keyes, Pr 0.71) | Unit Re of Schuabb et al. 2025 Table 1 (12.2e6/m) | within 1% |
| Taylor-Maccoll cone | Shock angle 10.27 deg and post-shock state (Table 1) | within 0.5% |
| Similarity boundary layer | eta_max convergence; adiabatic recovery factor ~ sqrt(Pr) | pass |
| Compressible LST (pressure formulation, symbolic operator) | NASA TP-2858 Table I (M = 1e-5) | matches to ~1e-9 |
| | NASA TP-2858 Table II (M = 4.5 oblique first mode) | omega_r to 7e-7, omega_i to 0.05% |
| Cone N-factors (parallel LST) | Schuabb Fig. 4, peak N at 300-500 kHz | 0.36-0.56 below DNS/PSE (Rn = 0.05 mm); see validation/ |
| Linear PSE (nonparallel + curvature) | Parallel limit = LST; x-independent flow = LST | 1e-10 / 1e-8 |
| Cone N-factors (PSE) | Schuabb Fig. 4(b), growth between two points per curve (convention-free) | within 0.17 (mean +0.5%); peaks within ~0.01-0.03 m (`validation/schuabb_growth_compare.py`) |
| Shock transmission (2-D and 3-D linear Rankine-Hugoniot) | O(eps^2) exact-jump residuals; weak-shock limit; Table 1 post-shock state | pass (`tests/test_shock_transmission.py`) |
| HLNS receptivity solver | Unforced growth vs PSE, 300 kHz | N within 0.01 (`tests/test_hlns.py`, `validation/hwt8_hlns_receptivity.py`) |
| Blunt-nose mean flow (NS, `nose_flow.py`) | Standoff (Billig), stagnation heat flux (Fay-Riddell), downstream similarity BL and Taylor-Maccoll p_w | Rn = 0.5 mm: all within targets; Rn = 0.05 mm: standoff 1.45x Billig, q 1.16x F-R (Re_Rn = 608, viscous shock layer); BL within 1%, p_w +2% |
| Curvilinear shock-fitted HLNS from the stagnation point (`hlns_curv.py`) | Quasi-steady limits: stagnation point 45.4, cone 1.954 (30 kHz) | 43.4 at s = 0.1 mm; cone 1.83-1.98 (`tests/test_hlns_curv.py`) |
| HLNS, planar slow wave | Schuabb Sec. 2.3 DNS wall amplitude, 300 kHz, Rn = 0.5 mm computed from the nose (`validation/nose_hlns.py dns`) | 0.38-0.59 of DNS with the Fourier amplitude convention, 0.76-1.18 with the peak convention (0.76-0.96 over 40-240 mm); independent of N and forcing cut (the sharp-tip model was 3.6-3.9x high) |
| HLNS, oblique waves (azimuthal modes, psi = 70 deg) | DNS-inferred tunnel-noise coefficient 0.32 (0.28-0.37) | converged from the nose, mode sums to 2e-4: C70 = 0.18 at the experimental Rn = 0.05 mm (RMS 0.07 of planar), 0.21 at Rn = 0.5 mm (0.29 of planar); about 0.55-0.65 of the DNS-inferred value, nothing fitted |
| Held-out HWT-8 onset (6 points) | Measured onset, Schuabb Fig. 15 | 0.30 stations RMS, bias +0.02, with receptivity computed from the experimental nose (Rn = 0.05 mm), nothing fitted to HWT-8 (0.50 with Rn = 0.5 mm); e^N at the DNS N 0.68, Pate correlation 0.53, planar receptivity 4.55 (`validation/hwt8_onset_prediction.py`) |

Validation data (experiment and DNS values, each with its source, provenance label and units)
live in `data/`; see `data/README.md` and `hyptran.data`.

Run the tests with `.venv/bin/python -m pytest -q`, and the cone check with
`.venv/bin/python -u validation/schuabb_nfactor.py` (about 11 minutes; uses single-threaded BLAS).

Resume notes: `reports/Hypersonic resume notes.md`.
