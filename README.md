# paper-experiments

Every figure, table and number in Victor's papers comes from one experiment here.
Private archive of the experiments behind papers (visualisations and free explorations live elsewhere). Rules decided in `[SETUP] Research` (2026-12-07).

## Layout
```
<paper>/                 one folder per paper (e.g. hubmetric = Hubness in Metric Spaces)
  README.md              the registry: one line per experiment
  <paper>_e<NN>/         one folder per experiment
    run.py               the code
    config.yaml          parameters and seeds
    out/                 outputs; every file name starts with the ID
_template/               copy this to start a new experiment
```

## Rules
1. **ID**: `<paper>_e<NN>`, numbered in order, never reused.
2. **Frozen once used**: when a result is in a paper, its folder is never edited.
   A fix or new parameters = a **new ID**; the registry says "replaces eNN because …".
3. **Permalink**: the registry links each kept experiment to its commit
   (`https://github.com/victorreyesgit/paper-experiments/tree/<commit>/<paper>/<ID>`).
4. **Outputs kept**: figures and small result files are committed; large data is not (`.gitignore`).
5. **Figures**: never JPG. Plots and 2D diagrams as vector PDF (dense scatters: rasterised points);
   3D, heatmaps, images as PNG 300 dpi; always a PNG preview.
6. **Paper side**: next to each figure, table or number in the LaTeX: `% exp: <ID>`.
   Nothing updates the paper automatically: copying a new result into Overleaf is a manual step.

## Workflow
| Step | Victor | Claude |
|---|---|---|
| Start | states the question in the `[P]` chat | gives the next ID, copies `_template/` |
| Run | chooses parameters, looks at the result | writes `run.py`, `config.yaml`, figures |
| Keep | says "keep", commits and pushes | adds the registry line and the permalink |
| Use | puts the result in Overleaf with `% exp: <ID>` | flags results without an ID when reviewing |
| Change | decides whether a fix is needed | makes a new ID that replaces the old one |

## Status values
`draft` (running, may change) · `kept` (pushed, permalink set) · `in paper` (frozen) · `replaced by eNN` · `dropped`
