# Sparkling Factory visual assets

The logo is based on the owner-supplied navy-and-cyan neural factory artwork. The mark is reconstructed as editable vector paths; the stacked wordmark is typeset on an integrated light brand field in the horizontal hero. Its geometry is retained with small vector approximations. The integrated light field protects the original navy mark's legibility.

## Palette

| Role | Color |
|---|---|
| Deep night background | `#0B122E` |
| Panel | `#152041` |
| Original logo navy | `#101952` |
| Original logo cyan | `#03FCFF` |
| Factory accent (agent activity and evidence) | `#39DFEA` |
| Human accent (decisions and approvals) | `#FFD18A` |
| Primary text | `#F5F7FF` |
| Secondary text | `#C0CCE5` |

The cyan/navy direction is sampled from the supplied logo. The surrounding night palette is a proposed extension, not a verified extraction of the Sparkling Neuronics website CSS. Amber is reserved for owner decisions and matters needing attention.

## Assets

- `logo.svg`: standalone icon, white field.
- `hero.svg`: horizontal wordmark and primary message.
- `two-modes.svg`: conceptual neural network of the main chat and its workers.
- `project-scale.svg`: development-only project figures, with labeled production/test proportions.
- `night-shift.svg`: graphical summary of the booking trial as reported in GUIDE.md, not the marketplace's actual night log.
- `social-preview.svg`: wide source asset for the GitHub social preview; export to PNG before setting the repository preview.
- `decision-log.svg`: illustrative entries adapted from the included example, not actual execution evidence.

The SVGs are self-contained, use system fonts and have no external scripts or images. Use real screenshots and recordings for later media additions; do not substitute invented evidence. The optional `tools/capture_mock.py` script captures the unchanged checkout example through its browser controls and exports `assets/mock-demo.gif`. Run it from a checkout with the documented optional tools; this capture is not yet committed or linked in the README.
