# DrawingPaintingPE — The "Pro Enough" Guide to Sketching, Drawing & Painting

A warm, zero-gatekeeping, deeply practical guide to sketching, drawing, and painting for anyone who has ever said *"I can't even draw a stick figure."*

## Files in This Repository

- **[`pro-enough-sketching-drawing-painting-guide.md`](pro-enough-sketching-drawing-painting-guide.md)** — Full Markdown source (with 10 custom SVG figures, 3 Mermaid diagrams, tables, and hands-on exercises).
- **[`pro-enough-sketching-drawing-painting-guide.html`](pro-enough-sketching-drawing-painting-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-sketching-drawing-painting-guide.pdf`](pro-enough-sketching-drawing-painting-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 10 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.

## What's Inside

1. **Part 1: Breaking the Blank-Page Freeze & Your First Kit** — Why drawing is a trainable observational & mechanical skill (90-second history from Lascaux to collapsible tin paint tubes & tablets), symbol drawing vs. observational drawing, pencil grips & ghosted marks, building a \$25 starter kit (graphite `4H`–`8B`, erasers, paper weight & tooth), and real studio safety (ventilation, heavy-metal pigments, and linseed-oil rag fire safety).
2. **Part 2: Seeing in Shapes, Form & Perspective** — Blind contour & negative space, 60-second gesture & line of action, comparative sighting/plumb lines & envelope block-in, the four 3D building blocks (sphere, cylinder, box, cone), painless 1-/2-/3-point perspective & ellipses (why coffee-mug rims flatten near eye level), and everyday proportions, landscapes & introductory Loomis-style head landmarks.
3. **Part 3: Value, Light, Shadow & Edges** — Squinting & the 5-/9-step value scales, the 8 zones of light and shadow on 3D form (and the Golden Rule keeping reflected light inside the Shadow Family), hard/soft/lost edge control, rendering ceramic, glass, metal, cloth, and foliage simply, and 2-inch Notan compositional thumbnails.
4. **Part 4: Entering Color & Choosing Your Painting Medium** — Hue/Value/Chroma, the 6-color Split-Primary Wheel (goodbye muddy greens & purples!), warm-light/cool-shadow temperature & limited palettes (Primary Triad & Zorn), an honest comparison of Watercolor, Gouache, Acrylic, Oil (including water-mixable/solvent-free oils), and Digital painting, brushes & surfaces, and foundational wet/opaque painting mechanics.
5. **Part 5: Running Project — From Blank Page to Finished Still Life in Three Stages** — Step-by-step walkthrough lighting, thumbnailing, blocking in, value-mapping, color-mixing, and painting a classic 3-object still life (cream ceramic mug, red apple, dark folded cloth) under a single desk lamp—with parallel tracks for transparent watercolor and opaque acrylic/gouache/oil.
6. **Part 6: Building a Habit, Real-World Workflows & Troubleshooting** — Fearless daily sketchbooks & urban sketching, master studies & life vs. reference photos, translating traditional skills to digital tablets, buying smart (100% cotton paper & pigment codes), and a diagnostic **"My Drawing or Painting Looks 'Off'"** troubleshooting playbook.
7. **Appendix A:** Sketching, Drawing & Painting Cheat Sheet (graphite grades, 8 shadow zones, split-primary recipes, medium matrix, brush shapes, 15-minute warm-up menu, pre-painting checklist).
8. **Appendix B:** Complete A–Z Glossary of drawing, painting, color, paper, brush, and studio terms.
9. **Appendix C:** Where to Learn More (classic books, free practice sites, and top visual-craft YouTube channels).

## Build

Regenerate the SVG figures and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/DrawingPaintingPE/pro-enough-sketching-drawing-painting-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-sketching-drawing-painting-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
