# DealSpec — interactive transaction diligence demo

[**Open the demo**](https://gchalono.github.io/dealspec-demo/)

A static, synthetic example of venture financing diligence: compare approved and proposed terms, inspect supporting fictional contractual excerpts, and explore the distributional impact of a liquidation-preference change.

The demo uses invented entities and documents. The selected exit model is a bounded, exact-rational calculation in the browser; contractual findings are precomputed illustrations. It is not legal advice, investment guidance, verified original-document extraction, or operative assurance. No uploads, authentication, backend, external requests or paid inference. 

## Run locally

Open `index.html` in a modern browser. For reproducible checks, run:

```sh
node qa/check_ui.js
python3 qa/check_waterfall.py
# With Python Playwright and supported Chromium installed:
python3 qa/chromium_smoke.py
```

The independent Python Fraction reference checked 262 scenario/multiple cases, including all slider positions and odd-cent inputs. The JS DOM contract harness exercises 5 findings, 9 exact source highlights, 4 walkthrough steps, rights filtering, 6 presets and 21 contextual links. These are implementation checks, not measures of real-world legal extraction accuracy.

Design references: [ConvNetJS](https://github.com/karpathy/convnetjs), [Circuit Tracing](https://www.anthropic.com/research/open-source-circuit-tracing), [Segment Anything](https://segment-anything.metademolab.com/demo), [Depth Pro](https://machinelearning.apple.com/research/depth-pro), and [Fred Hohman's research portfolio](https://fredhohman.com/). No branding or external code copied.

The static page is separate from the private DealSpec application. 
