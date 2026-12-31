# field-map-angles

To check that the field of an MRI magnet is uniform, a half circle of probes turns inside it and stops at 12, 24 or 36
angles. Fewer stops is faster. **When does it hide something?**

Everything here is simulated: 400 invented magnets before the field is corrected (shimming) and 400 after, read by an
array of 24 probes with 0.1 ppm of noise. Defects stop at degree 14, their sizes are my choice.

| Peak-to-peak read, as a share of the true one | 12 angles | 16 | 24 | 36 |
|---|---|---|---|---|
| Before shimming, mean | 97 % | 98 % | 99 % | 99 % |
| Before shimming, maps that miss more than 10 % | 1.5 % | 0 % | 0 % | 0 % |
| After shimming, mean | 92 % | 94 % | 97 % | 98 % |
| After shimming, maps that miss more than 10 % | **35 %** | 17 % | **1 %** | 0 % |

Why: shimming removes the slow waves, which 12 angles see well. What is left is finer. A defect with twelve bumps
around the axis is read as perfectly flat with 12 stops (0.00 ppm instead of 5.7) and almost fully with 24.

So: 12 angles to follow the shimming, 24 for the figure written in the report, and the number of angles next to the
figure.

## Limits

No real magnet and no real instrument. Probe position errors, field drift and the shape of real defects are not
included. A real magnet can fade faster or slower than mine, which changes the shares, not the reason.

## Run

    pip install numpy scipy pytest
    python trial.py
    pytest
