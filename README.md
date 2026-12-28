# A late return of two flavor spins

[29-page analysis](proof.pdf) · [text](proof.md) · [sources and checks](log.md)

For the two opposite beams on pages 2–3, does the scaled survival probability have an Airy-squared profile near return number floor(log n)? The times and shift are specified. No smoothing or peak fitting.

For review: a first macroscopic pulse law, a return operator up to phase, convergence for each fixed number of returns and an Airy limit **in the iterated order**. The open question instead increases return number with beam population. Pages 23–25 also give sufficient spectral hypotheses; we do not assert them.

## Finite calculations

Tested with Python 3.12.3. [echo.py](echo.py) obtains trial modes from SciPy and bounds the error by initial mismatch plus elapsed time times the residual norm. Ball arithmetic applies to the actual approximate vectors, not just to a formal spectral integral. See page 26. It does not need a lower bound on energy gaps.

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 python-flint==0.9.0
python echo.py 128 512 2048
```

Use populations per beam, integers at least three. The three requests above reproduce the tables on page 27. The scaled lines include m^(2/3); the two fixed lines have no such multiplier. The displayed limit is a comparison, not an error enclosure for the asymptotics. If the amplitude budget cannot be certified the calculation stops.

## Independent checks

```sh
python -m pip install sympy==1.14.0 mpmath==1.3.0
python audit.py
```

Run [audit.py](audit.py) with assertions enabled. It checks two matrix identities, compares 15 full matrix exponential evaluations with residual intervals, evaluates the limiting Fourier integrals two ways and tests three corrupted modal inputs. Large finite deviations from the Airy curve are compatible with slow convergence and also motivate looking for a disproof.

[68 selected development records](development.jsonl) include literature checks, technical drafts, progress updates and test results. They are excerpts, not a full transcript. Use the final files for reproduction. Rebuild the PDF using [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
