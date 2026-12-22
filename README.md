# DealSpec — interactive transaction diligence demo

[Public demo](https://gchalono.github.io/dealspec-demo/) (the currently deployed release may precede this review candidate).

A static, wholly invented venture-financing case: compare approved and proposed terms, inspect source excerpts and model exit distributions. No private documents, benchmark answers or credentials. No uploads, authentication, backend, external requests or paid inference. The analytical findings are precomputed examples; the bounded exact-rational waterfall runs in the browser. No real-world assurance or operative legal determination.

## Acceptance remediation candidate

- The fictional Series B purchaser is Juniper Pilot Fund I, LP. The pro forma schedule explicitly assigns both preferred classes to Juniper and all common shares to other holders. Combined-holder results assume those allocations survive to the modeled exit; no current holdings are established.
- Class payout changes at $8m: Series B +$3m, A −$2m, common −$1m. Juniper (A+B) +$1m, other holders −$1m. At $4m Juniper's combined change is zero; at $80m the modeled payout difference converges to zero. The class allocation/conversion code is unchanged from public v2.
- Missing charter and consent evidence is explicitly flagged; priority, conversion and existing Series A preference are hypothetical assumptions, not legal entitlements. No particular consent is asserted to be legally required.
- Exactly one additional numerical challenge: fictional historical Series A 2m shares × $2 = $4m, compared with $4.2m reported. Difference: $200k; cause, amendment, actual settlement and breach unresolved. Exit modeling retains the explicitly stipulated $4m basis. All private-application capability and test-count assertions were removed; architecture is conceptual.

## Reproduction

Open `index.html` in a browser. Tests (development only):

```sh
node qa/check_ui.js
python3 qa/check_waterfall.py
python3 qa/check_boundary.py
# Install Python Playwright and supported Chromium as appropriate:
python3 qa/chromium_smoke.py
```

Author-side local checks: 342 scenario/multiple comparisons (161 slider positions × two, 10 additional odd-cent exits × two), 171 paired holder attribution checks, all cent reconciliations, 5 findings, 9 exact source highlights, 4 walkthrough steps, 8 presets and 29 contextual links. No class-payout discrepancies or unresolved statuses in the tested modeled range. Browser acceptance must be checked for the exact candidate workflow revision; prior public v2's Chromium success cannot substitute. Independent reviewer acceptance remains a separate gate.

Design references: [ConvNetJS](https://github.com/karpathy/convnetjs), [Circuit Tracing](https://www.anthropic.com/research/open-source-circuit-tracing), [Segment Anything](https://segment-anything.metademolab.com/demo), [Depth Pro](https://machinelearning.apple.com/research/depth-pro), and [Fred Hohman's research portfolio](https://fredhohman.com/). No branding or external code copied.
