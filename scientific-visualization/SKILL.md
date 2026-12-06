---
name: scientific-visualization
description: Create, revise, or review scientific figures for papers, posters, talks, and supplements. Use for plots that need to show uncertainty, comparisons across panels, microscopy images, or journal-specific exports.
---

# Scientific Visualization

Start with the comparison the reader should make. Identify what was measured, the units, which observations are independent, and where the figure will appear. Use the project's plotting stack. If a choice about the data would change the conclusion, ask or leave it explicit in a provisional figure.

## Show what the data support

- Use points on a common scale for comparisons. Show individual observations when they add context. For paired or repeated measurements, connect observations from the same unit when that makes the comparison clearer.
- Name the estimate and interval in the caption, along with the sample size and what counts as one replicate. If you calculate an interval, account for clustering or repeated measurements at the appropriate level. Plot approved estimates and intervals directly when they are supplied.
- Distinguish missing measurements, measured zeros, exclusions, and values below a detection limit. Break lines where scheduled observations are missing. Identify fitted or interpolated segments in the legend or caption.
- Start bars at zero when their length represents magnitude. Choose point or line limits that make the relevant range clear. Label log scales and explain how nonpositive values were handled. Use matching axis or color limits for panels meant to be compared directly.
- Keep raw inputs intact. Keep the plotting code and record any filters, unit conversions, normalization, binning, or smoothing that affect the figure. For microscopy, derive scale bars from calibration and disclose cropping and intensity adjustments. Use comparable display settings when readers are meant to compare intensities.

## Make the comparison legible

Design at the final display size. Use a consistent panel order, units, and group encoding. Give categories distinct markers, line styles, or direct labels as well as color. Use a sequential color map for ordered magnitudes and a diverging map around a meaningful reference such as zero. Show what missing cells mean in a heatmap.

Write a caption that explains the marks and intervals. For web figures, include alt text and give complex charts a text description or accessible data table. Keep essential values and conclusions available without hover. [W3C guidance on complex images](https://www.w3.org/WAI/tutorials/images/complex/)

## Export and hand off

If a journal is named, consult its official instructions for the submission stage and figure type when choosing dimensions, formats, and resolution. Otherwise, use the intended medium to set the size. Prefer vector output for text and linework when accepted. For raster images, calculate effective resolution from native pixel dimensions at the placed size. With Matplotlib, use the figure dimensions to set the page size and avoid tight cropping when that size must be exact. With Plotly, use HTML for interaction and export a static file if requested. [Matplotlib export](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html) · [Plotly static export](https://plotly.com/python/static-image-export/)

Open the exported figure once at its intended size. Check for clipped marks or labels, mismatched scales or legends, unreadable text, and export properties required by the destination. For a review-only request, lead with issues that could change the reader's interpretation and point to the affected panel.
