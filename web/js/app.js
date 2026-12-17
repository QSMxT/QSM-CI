// Shared chrome (nav + footer) and helpers for the QSM-CI site.
// Loaded before Alpine so the page component factories can use these globals.

// Cross-project "ecosystem bar" shared across all QSM sites (see QSMxT/qsmxt.github.io).
(function () {
  const s = document.createElement("script");
  const local = location.hostname === "localhost" || location.hostname === "127.0.0.1";
  s.src = local ? "/qsm-nav.js" : "https://qsmxt.github.io/qsm-nav.js";
  s.dataset.current = "ci";
  document.head.appendChild(s);
})();

const GH = "https://github.com/QSMxT/QSM-CI";
// Stages pipeline.py does not score (qsm_ci.stages.scorable is False): no metric set for their output.
const UNSCORED_STAGES = new Set(["brain-extraction"]);

// ---- theme (dark mode) ------------------------------------------------------
function applyTheme() {
  const saved = localStorage.getItem("qsmci-theme");
  // Dark-first across the QSM family: default to dark unless the user chose light.
  const dark = saved ? saved === "dark" : true;
  document.documentElement.classList.toggle("dark", dark);
}
function toggleTheme() {
  const dark = !document.documentElement.classList.contains("dark");
  localStorage.setItem("qsmci-theme", dark ? "dark" : "light");
  document.documentElement.classList.toggle("dark", dark);
  injectChrome();
}
applyTheme();  // run immediately (app.js loads in <head>) to avoid a flash

// Mobile nav dropdown toggle (hamburger). The links collapse below md; this shows/hides them.
function toggleNav() {
  const m = document.getElementById("nav-mobile");
  if (m) m.classList.toggle("hidden");
}

const SUN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
const MOON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>';

// Dark-mode colour layer, scoped to <main>, so page content picks up dark styling without a
// dark: variant on every element (nav/footer are themed in injectChrome; submission page also
// uses explicit dark: variants with matching colours).
(function injectThemeCSS() {
  const css = `
  /* base form control styling (Tailwind CDN has no forms plugin) */
  main input:not([type=checkbox]):not([type=radio]):not([type=range]),main select,main textarea{
    padding:.5rem .75rem;border:1px solid #d1d5db;border-radius:.5rem;font-size:.875rem;line-height:1.25rem;background-color:#fff;transition:border-color .12s,box-shadow .12s}
  main input:not([type=checkbox]):not([type=radio]):not([type=range]):focus,main select:focus,main textarea:focus{
    outline:none;border-color:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.22)}
  main select{padding-right:2rem;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='none' stroke='%239ca3af' stroke-width='2'%3E%3Cpath d='M4 6l4 4 4-4'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right .6rem center;-webkit-appearance:none;appearance:none}
  main ::placeholder{color:#9ca3af}
  html.dark main input:not([type=checkbox]):not([type=radio]):not([type=range]),html.dark main select,html.dark main textarea{background-color:#1f2937;border-color:#374151;color:#f3f4f6}
  html.dark main ::placeholder{color:#6b7280}
  html.dark main .bg-white{background-color:#111827}
  html.dark main .bg-gray-50{background-color:#1f2937}
  html.dark main .bg-gray-100{background-color:#1f2937}
  html.dark main .border-gray-200,html.dark main .border-gray-100{border-color:#1f2937}
  html.dark main .border-gray-300{border-color:#374151}
  html.dark main .divide-gray-100>:not([hidden])~:not([hidden]),html.dark main .divide-gray-800>:not([hidden])~:not([hidden]){border-color:#1f2937}
  html.dark main .bg-emerald-50{background-color:rgba(16,185,129,.13)}
  html.dark main .text-emerald-700{color:#6ee7b7}
  html.dark main .text-emerald-600{color:#34d399}
  html.dark main .ring-emerald-100{--tw-ring-color:rgba(16,185,129,.25)}
  html.dark main .hover\\:bg-emerald-100:hover{background-color:rgba(16,185,129,.2)}
  html.dark main .text-gray-900{color:#f3f4f6}
  html.dark main .text-gray-700{color:#d1d5db}
  html.dark main .text-gray-600,html.dark main .text-gray-500{color:#9ca3af}
  html.dark main .text-gray-400{color:#6b7280}
  html.dark main .text-gray-300{color:#4b5563}
  html.dark main .hover\\:bg-gray-50:hover{background-color:#1f2937}
  html.dark main .hover\\:bg-emerald-50\\/40:hover,html.dark main .hover\\:bg-emerald-50:hover{background-color:rgba(16,185,129,.1)}
  html.dark main .group:hover .group-hover\\:bg-emerald-50\\/40{background-color:rgba(16,185,129,.1)}
  html.dark main .bg-gray-50\\/70{background-color:#0f172a}
  html.dark main input,html.dark main select{background-color:#1f2937;border-color:#374151;color:#f3f4f6}
  html.dark main .ring-gray-200,html.dark main .ring-gray-300{--tw-ring-color:#374151}
  html.dark main .shadow-sm{box-shadow:0 1px 2px 0 rgba(0,0,0,.4)}
  html.dark .from-emerald-50\\/70{--tw-gradient-from:rgba(2,44,34,.4) var(--tw-gradient-from-position)}`;
  const s = document.createElement("style");
  s.textContent = css;
  document.addEventListener("DOMContentLoaded", () => document.head.appendChild(s));
})();

// Global hover tooltip: any element with a [data-tip] attribute shows a styled tooltip. Rendered in a
// single body-level layer (position:fixed) so it never clips inside overflow/scroll containers such as
// the leaderboard table. Add `has-tip` for the dotted-underline "hover me" affordance.
(function tooltips() {
  const css = `
  .has-tip{cursor:help;border-bottom:1px dotted rgba(107,114,128,.55)}
  .qsm-tip{position:fixed;z-index:9999;max-width:270px;background:#111827;color:#f3f4f6;font-size:11px;
    font-weight:400;line-height:1.5;letter-spacing:normal;text-transform:none;text-align:left;
    padding:8px 10px;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.35);pointer-events:none;
    opacity:0;transition:opacity .12s;display:none}
  .qsm-tip.show{opacity:1}
  html.dark .qsm-tip{background:#0b1220;box-shadow:0 10px 30px rgba(0,0,0,.6);outline:1px solid rgba(148,163,184,.15)}`;
  let tip = null, cur = null;
  // Follow the cursor: offset below-right, flipping to the other side near a viewport edge.
  const positionAt = (x, y) => {
    if (!tip) return;
    const tw = tip.offsetWidth, th = tip.offsetHeight, pad = 8, off = 16;
    let left = x + off, top = y + off;
    if (left + tw > window.innerWidth - pad) left = x - tw - off;
    if (top + th > window.innerHeight - pad) top = y - th - off;
    tip.style.left = Math.max(pad, left) + "px";
    tip.style.top = Math.max(pad, top) + "px";
  };
  const show = (target, x, y) => {
    const text = target.getAttribute("data-tip"); if (!text) return;
    cur = target;
    if (!tip) { tip = document.createElement("div"); tip.className = "qsm-tip"; document.body.appendChild(tip); }
    tip.textContent = text; tip.style.display = "block";
    positionAt(x, y); tip.classList.add("show");
  };
  const hide = () => { cur = null; if (tip) { tip.classList.remove("show"); tip.style.display = "none"; } };
  document.addEventListener("mouseover", (e) => { const t = e.target.closest?.("[data-tip]"); if (t) show(t, e.clientX, e.clientY); });
  document.addEventListener("mousemove", (e) => {
    if (!cur) return;
    if (e.target.closest?.("[data-tip]") === cur) positionAt(e.clientX, e.clientY); else hide();
  });
  document.addEventListener("mouseout", (e) => { const t = e.target.closest?.("[data-tip]"); if (t === cur && !t?.contains(e.relatedTarget)) hide(); });
  document.addEventListener("mousedown", hide, true);
  // Keyboard: a focused [data-tip] element (the findings marks are focusable links) shows its tip
  // anchored below its box, so Tab-ing through a figure reads the same values hovering does.
  document.addEventListener("focusin", (e) => {
    const t = e.target.closest?.("[data-tip]"); if (!t) return;
    const b = t.getBoundingClientRect(); show(t, b.left + b.width / 2, b.bottom);
  });
  document.addEventListener("focusout", (e) => { if (e.target.closest?.("[data-tip]") === cur) hide(); });
  const s = document.createElement("style"); s.textContent = css;
  document.addEventListener("DOMContentLoaded", () => document.head.appendChild(s));
})();

// Metric metadata: label, unit, better direction, decimals, and a plain-language description
// (surfaced as hover tooltips). Descriptions mirror eval/qsm_eval.py (ported from QSM.rs).
// Every key here is a field a run can actually carry, under .metrics or (the resource fields) at
// its top level, so val(run, key) is always the value. Two optional fields serve the tables built
// by metricColumns():
//   short  the column header to use where the table's own grouping already supplies the context
//          ("MSPE" under a "χ+ paramagnetic" heading, where the standalone label is "χ+ MSPE").
//   grp    the reference tier on the in-vivo board's two-tier header. Only the χ33 keys carry it:
//          an unsuffixed key there is scored against COSMOS (see INVIVO_COLS in results.html).
//   target the ideal value of a signed metric (1 for a calibration slope, 0 for an offset, excess or
//          leakage slope): tables then sort and rank by the distance |v − target| (metricRankVal),
//          while still showing v. A key without `target` ranks by its value.
const METRICS = {
  mspe:            { label: "Ridani MSPE",      unit: "%", better: "lower",  dp: 1,
    desc: "Mean squared percentage error of ROI means (Ridani et al., MRM 2026): a per-region quantification-bias metric, comparable to the paper's published χ-separation numbers." },
  mev:             { label: "MEV",              unit: "%", better: "lower",  dp: 1,
    desc: "Maximum error variation (Ridani et al. 2026, Fig 5): the fractional drop in χ− error from fibres parallel to B0 to perpendicular. High = strongly orientation-dependent error; a diagnostic, not a ranking metric." },
  nrmse:           { label: "NRMSE",            unit: "%", better: "lower",  dp: 1,
    desc: "Normalized root-mean-square error within the mask, after demeaning both maps. 0 = perfect; ~100% ≈ a flat map (the do-nothing baseline)." },
  nrmse_detrend:   { label: "Detrended NRMSE",  unit: "%", better: "lower",  dp: 1, short: "Detrended",
    desc: "NRMSE after correcting a global linear scaling of the reconstruction: measures error independent of overall contrast/gain." },
  nrmse_tissue:    { label: "Tissue NRMSE",     unit: "%", better: "lower",  dp: 1,
    desc: "Demeaned NRMSE restricted to brain-tissue regions (grey + white matter)." },
  nrmse_blood:     { label: "Blood NRMSE",      unit: "%", better: "lower",  dp: 1,
    desc: "Demeaned NRMSE restricted to venous blood regions." },
  nrmse_dgm:       { label: "DGM NRMSE",        unit: "%", better: "lower",  dp: 1,
    desc: "Demeaned NRMSE restricted to the deep grey-matter nuclei." },
  dgm_linearity:   { label: "DGM linearity",    unit: "",  better: "lower",  dp: 3,
    desc: "|1 − slope| of mean reconstructed vs. true susceptibility across the six deep grey-matter nuclei. 0 = a perfectly linear response." },
  calc_moment_dev: { label: "Calcification dev.",unit: "", better: "lower",  dp: 2,
    desc: "Absolute error in the total susceptibility moment recovered inside the calcification." },
  calc_streak:     { label: "Streak",           unit: "",  better: "lower",  dp: 3,
    desc: "Streaking-artefact level around the calcification: residual spread near its rim, relative to the calcification's mean susceptibility." },
  correlation:     { label: "Correlation",      unit: "",  better: "higher", dp: 3, short: "Corr.",
    desc: "Pearson correlation between reconstructed and ground-truth χ within the mask. 1 = perfect." },
  xsim:            { label: "XSIM",             unit: "",  better: "higher", dp: 3, short: "xSIM",
    desc: "Structural-similarity index tuned for QSM (5×5×5 windows). 1 = identical to the ground truth." },
  hfen:            { label: "HFEN",             unit: "%", better: "lower",  dp: 1,
    desc: "High-Frequency Error Norm (%): error in a Laplacian-of-Gaussian high-pass of the map, i.e. how well fine edges/detail are recovered relative to the ground truth. 0 = perfect. The classic 2016 QSM Reconstruction Challenge fine-detail metric." },
  coverage:        { label: "Coverage",         unit: "",  better: "higher", dp: 3,
    desc: "Fraction of the brain mask where the method produced a finite, non-zero value. Every metric is scored over the whole mask, so an eroded rim or a failed region counts as error; coverage says how much of a score drop is missing brain rather than wrong values. 1 = the full mask." },
  para_leak:       { label: "χ−→χ+ leak",       unit: "",  better: "lower",  dp: 3, target: 0,
    desc: "Whole-brain regression slope of χ+ on the χ− ground truth: the fraction of diamagnetic signal bleeding into the paramagnetic map. 0 = clean; positive = χ− bleeds into χ+; negative = over-separation (χ+ suppressed where χ− is strong). Unlike xSIM it isn't fooled by the shared R2' common mode." },
  dia_leak:        { label: "χ+→χ− leak",       unit: "",  better: "lower",  dp: 3, target: 0,
    desc: "Whole-brain regression slope of χ− on the χ+ ground truth: the fraction of paramagnetic signal bleeding into the diamagnetic map. 0 = clean; positive = χ+ bleeds into χ−; negative = over-separation (χ− suppressed where χ+ is strong). Unlike xSIM it isn't fooled by the shared R2' common mode." },
  runtime_s:       { label: "Runtime",          unit: "s", better: "lower",  dp: 1,
    desc: "Wall-clock time to produce this output; for a combined pipeline, the sum of its field-mapping, background-removal and dipole-inversion stages. Measured on GitHub-hosted runners (≈4 vCPU, 16 GB RAM, no GPU, so learning-based methods run on CPU); treat it as relative speed, not an absolute benchmark." },
  mem_peak_bytes:  { label: "Peak memory",       unit: "",  better: "lower",  dp: 0,
    desc: "Peak resident memory (max RSS) sampled once per second while the method runs: the RAM it needs to fit on a machine. Measured on the CI runners; treat it as relative, not an absolute benchmark." },
  cpu_cores_avg:   { label: "Avg CPU",           unit: " cores", better: "higher", dp: 1,
    desc: "Average CPU cores busy over the run (CPU-time ÷ wall-time): how well the method parallelises. ~1 = single-threaded, higher = more cores used at once. A utilisation indicator, not a quality score; measured on the CI runners." },

  // χ-separation: a method outputs a paramagnetic (χ+) and a diamagnetic (χ−) map, so the accuracy
  // metrics above are scored per source and stored under a para_/dia_ prefix. para_leak / dia_leak
  // are the cross-contamination terms and sit above, with the keys they can also appear beside.
  // The split/total error keys need both sources (qsm_eval.chisep_joint_metrics, whose comments give
  // the definitions and the reasoning).
  split_rms_rw:        { label: "Split error",      unit: " ppb", better: "lower", dp: 1,
    desc: "RMS separation error, weighted by region (ppb). Per voxel, the split error is ½[(χ+ est − true) + (|χ−| est − true)]: the part of the error that moves susceptibility between χ+ and χ− while leaving χ+ − |χ−| alone. It does not count error in the total itself (an input error a method puts entirely into one source counts half here). A method that keeps the total exactly has this one error in both maps, which per-source metrics count twice. The mean squared error is taken in each tissue class (iron nuclei, thalamus, white matter, cortical grey matter, CSF, veins), the classes are averaged with equal weight, and the root is taken, so the iron nuclei (under 2 % of the brain) count as much as white matter. 0 = perfect. Lower is better." },
  total_rms_rw:        { label: "Total error",      unit: " ppb", better: "lower", dp: 1,
    desc: "RMS error of the total χ+ − |χ−| against the true total (ppb), weighted by region like the split error. This part does not depend on how the method divides χ between the sources: it comes from the inputs or from the method changing the total it was given. With ground-truth inputs a method that keeps the total it was given scores near 0 (a few ppb on the mesoscopic phantoms, where the χ map carries orientation-dependent χ− that the scored χ− leaves out). Lower is better." },
  split_rms:           { label: "Split error (brain)", unit: " ppb", better: "lower", dp: 1,
    desc: "RMS split error over the whole brain mask, every voxel weighted equally (ppb). Dominated by white and cortical grey matter, where χ+ is near 0; the region-weighted split error is the headline. Lower is better." },
  total_rms:           { label: "Total error (brain)", unit: " ppb", better: "lower", dp: 1,
    desc: "RMS error of the total χ+ − |χ−| over the whole brain mask, every voxel weighted equally (ppb). Lower is better." },
  para_mspe:           { label: "χ+ Ridani MSPE",   unit: "%", better: "lower",  dp: 1, short: "Ridani MSPE",
    desc: "Per-ROI mean squared percentage error of χ+ (Ridani et al., MRM 2026): for each region, the squared relative error of the region's MEAN χ+, averaged over the iron nuclei and cortical grey matter. Comparable to the paper's numbers. Blind spots: errors that cancel within a region, and white matter (left out because χ+ there is near 0). Lower is better." },
  para_correlation:    { label: "χ+ correlation",   unit: "",  better: "higher", dp: 3, short: "Corr.",
    desc: "Pearson correlation of the χ+ map with its ground truth within the brain mask. 1 = perfect. Higher is better." },
  para_dgm_slope:      { label: "χ+ DGM slope",     unit: "",  better: "lower",  dp: 2, short: "DGM slope", target: 1,
    desc: "Slope of estimated vs true mean χ+ across the six iron nuclei (a line fitted through the region means). 1 = correct contrast between nuclei; below 1 = iron under-estimated in proportion. Ranked by distance from 1." },
  para_dgm_offset:     { label: "χ+ DGM offset",    unit: " ppb", better: "lower", dp: 1, short: "DGM offset", target: 0,
    desc: "Offset of that line (ppb): a χ+ bias shared by all the iron nuclei. 0 = none. Ranked by distance from 0." },
  para_wm_excess:      { label: "χ+ excess in WM",  unit: " ppb", better: "lower", dp: 1, short: "WM excess", target: 0,
    desc: "Mean of (estimated − true) χ+ in white matter (ppb), where myelin dominates: diamagnetic signal turned into false χ+, or χ+ suppressed there if negative. 0 = none. Ranked by distance from 0." },
  para_calc_excess:    { label: "χ+ excess in Ca",  unit: " ppb", better: "lower", dp: 1, short: "Ca excess", target: 0,
    desc: "Mean of (estimated − true) χ+ in the calcification (ppb): calcium turned into false χ+. Shown only for datasets whose calcification carries χ. 0 = none. Ranked by distance from 0." },
  para_xsim:           { label: "χ+ xSIM",          unit: "",  better: "higher", dp: 3, short: "xSIM",
    desc: "Structural similarity of the χ+ (paramagnetic, iron) map vs ground truth. Higher is better." },
  para_nrmse:          { label: "χ+ NRMSE",         unit: "%", better: "lower",  dp: 1, short: "NRMSE",
    desc: "Demeaned normalised RMS error of χ+ vs ground truth (%). Lower is better." },
  para_nrmse_detrend:  { label: "χ+ detr. NRMSE",   unit: "%", better: "lower",  dp: 1,
    desc: "χ+ NRMSE after correcting a global linear scale (independent of a method's assumed Dr). Lower is better." },
  para_nrmse_dgm:      { label: "χ+ DGM NRMSE",     unit: "%", better: "lower",  dp: 1, short: "DGM NRMSE",
    desc: "χ+ error in deep gray matter (iron) (%). Lower is better." },
  para_dgm_linearity:  { label: "χ+ DGM linearity", unit: "",  better: "lower",  dp: 3, short: "DGM linearity",
    desc: "|1 − slope| of χ+ across DGM iron regions; 0 = perfect iron quantification. Lower is better." },
  para_nrmse_blood:    { label: "χ+ vein NRMSE",    unit: "%", better: "lower",  dp: 1, short: "Vein NRMSE",
    desc: "χ+ error in venous blood (%). Lower is better." },
  dia_mspe:            { label: "χ− Ridani MSPE",   unit: "%", better: "lower",  dp: 1, short: "Ridani MSPE",
    desc: "Per-ROI mean squared percentage error of χ− (Ridani et al., MRM 2026, Fig 3): for each white-matter fibre bundle, the squared relative error of the bundle's MEAN χ−, averaged over the bundles. Comparable to the paper's numbers. Blind spots: it looks only at white matter, so false χ− in the iron nuclei goes unseen, and errors that cancel within a bundle. Lower is better." },
  dia_correlation:     { label: "χ− correlation",   unit: "",  better: "higher", dp: 3, short: "Corr.",
    desc: "Pearson correlation of the χ− map with its ground truth within the brain mask. 1 = perfect. Higher is better." },
  dia_wm_slope:        { label: "χ− WM slope",      unit: "",  better: "lower",  dp: 2, short: "WM slope", target: 1,
    desc: "Slope of estimated vs true mean |χ−| across the white-matter fibre bundles (a line fitted through the bundle means). 1 = correct myelin contrast; below 1 = flattened. Ranked by distance from 1." },
  dia_wm_offset:       { label: "χ− WM offset",     unit: " ppb", better: "lower", dp: 1, short: "WM offset", target: 0,
    desc: "Offset of that line (ppb): a |χ−| bias shared by all the bundles. 0 = none. Ranked by distance from 0." },
  dia_dgm_slope:       { label: "χ− DGM slope",     unit: "",  better: "lower",  dp: 2, short: "DGM slope", target: 1,
    desc: "Slope of estimated vs true mean |χ−| across the six iron nuclei, whose true |χ−| is 10–30 ppb, not 0. 1 = correct. The true range is narrow, so read it with the offset. Ranked by distance from 1." },
  dia_dgm_offset:      { label: "χ− DGM offset",    unit: " ppb", better: "lower", dp: 1, short: "DGM offset", target: 0,
    desc: "Offset of that line (ppb): a |χ−| bias shared by the iron nuclei. 0 = none. Ranked by distance from 0." },
  dia_fe_excess:       { label: "χ− excess in iron", unit: " ppb", better: "lower", dp: 1, short: "Fe excess", target: 0,
    desc: "Mean of (estimated − true) |χ−| in the six iron nuclei (ppb): iron turned into false χ−, or χ− dropped there if negative. Measured against the true |χ−| there, which is 10–30 ppb, not 0. 0 = none. Ranked by distance from 0." },
  dia_xsim:            { label: "χ− xSIM",          unit: "",  better: "higher", dp: 3, short: "xSIM",
    desc: "Structural similarity of the χ− (diamagnetic, myelin/calcium) map vs ground truth. Higher is better." },
  dia_nrmse:           { label: "χ− NRMSE",         unit: "%", better: "lower",  dp: 1, short: "NRMSE",
    desc: "Demeaned normalised RMS error of χ− vs ground truth (%). Lower is better." },
  dia_nrmse_detrend:   { label: "χ− detr. NRMSE",   unit: "%", better: "lower",  dp: 1,
    desc: "χ− NRMSE after correcting a global linear scale (independent of a method's assumed Dr). The map anisotropy makes hardest. Lower is better." },
  dia_calc_moment_dev: { label: "χ− Ca dev",        unit: "",  better: "lower",  dp: 3, short: "Ca dev",
    desc: "Deviation of the recovered calcification's susceptibility moment. Shown only for datasets whose calcification carries χ. Lower is better." },
  dia_calc_streak:     { label: "χ− streak",        unit: "",  better: "lower",  dp: 3, short: "Streaking",
    desc: "Streaking-artifact level around the calcification. Shown only for datasets whose calcification carries χ. Lower is better." },
  dia_mev:             { label: "χ− MEV",           unit: "%", better: "lower",  dp: 1, short: "MEV",
    desc: "Maximum error variation (Ridani et al. 2026, Fig 5): fractional drop in χ− error from fibres parallel to B0 to perpendicular. High = strongly orientation-dependent; a diagnostic, not a ranking metric." },

  // In vivo (2016 challenge): every method is scored against TWO references, so pipeline.py merges a
  // second copy of the accuracy metrics under an `_sti` suffix. The unsuffixed keys above carry the
  // COSMOS (primary) scores; these carry STI χ33.
  nrmse_sti:           { label: "NRMSE (STI χ33)",     unit: "%", better: "lower",  dp: 1, short: "NRMSE",     grp: "sti",
    desc: "Demeaned NRMSE vs the STI χ33 reference (%). Lower is better." },
  nrmse_detrend_sti:   { label: "Detrended NRMSE (STI χ33)", unit: "%", better: "lower", dp: 1, short: "Detrended", grp: "sti",
    desc: "Detrended NRMSE vs STI χ33 (%). Lower is better." },
  xsim_sti:            { label: "XSIM (STI χ33)",      unit: "",  better: "higher", dp: 3, short: "xSIM",      grp: "sti",
    desc: "QSM structural-similarity index vs STI χ33. Higher is better." },
  correlation_sti:     { label: "Correlation (STI χ33)", unit: "", better: "higher", dp: 3, short: "Corr.",    grp: "sti",
    desc: "Pearson correlation vs STI χ33. Higher is better." },
  hfen_sti:            { label: "HFEN (STI χ33)",      unit: "%", better: "lower",  dp: 1, short: "HFEN",      grp: "sti",
    desc: "High-Frequency Error Norm vs STI χ33 (%). Lower is better." },
};
// Metric column order for the in-silico tables and the submission-page metric list, written out
// rather than read off the METRICS declaration order: ordering is data, so adding a key to the
// registry above can't silently reshuffle every table. The resource fields trail, and metricCols()
// appends them separately because they live at the top level of a run, not under .metrics.
const METRIC_ORDER = [
  "mspe", "mev", "nrmse", "nrmse_detrend", "nrmse_tissue", "nrmse_blood", "nrmse_dgm",
  "dgm_linearity", "calc_moment_dev", "calc_streak", "correlation", "xsim", "hfen", "coverage",
  "para_leak", "dia_leak",
  "runtime_s", "mem_peak_bytes", "cpu_cores_avg",
];
const RESOURCE_COLS = ["runtime_s", "mem_peak_bytes", "cpu_cores_avg"];
const PREFERRED = METRIC_ORDER.filter((k) => !RESOURCE_COLS.includes(k));

// Three χ-separation columns are DERIVED: index.json stores only the per-source pair, and the column
// is its mean. They live beside METRICS rather than in it, because everything that walks METRICS
// probes val(run, key) for a stored field — a derived key there would read as a metric every run is
// missing. `from` names the pair to average; metricMeta()/metricVal() then treat stored and derived
// keys alike, so a table orders, formats, sorts and ranks them without caring which it has.
const DERIVED_METRICS = {
  avg_mspe: { label: "Avg Ridani MSPE", unit: "%", better: "lower", dp: 1, from: ["para_mspe", "dia_mspe"],
    desc: "Mean of the χ+ and χ− per-ROI MSPE of Ridani et al. (MRM 2026): the squared relative error of region MEANS, χ+ over the iron nuclei and cortex, χ− over the white-matter fibre bundles. Comparable to the paper's numbers. Blind spots: false χ− in the iron nuclei (χ− is scored in white matter only), errors that cancel within a region, and, because the given total ties the two maps together, one mis-division is counted in both. Lower is better." },
  avg_ndt:  { label: "Avg detr. NRMSE", unit: "%", better: "lower", dp: 1, from: ["para_nrmse_detrend", "dia_nrmse_detrend"],
    desc: "Mean of the χ+ and χ− linearly-detrended NRMSE: a voxelwise source-separation error, scale-independent (fair to a method's assumed Dr) and, unlike xSIM, sensitive to the magnitude error white-matter anisotropy induces. Lower is better." },
  avg:      { label: "Avg xSIM", unit: "", better: "higher", dp: 3, from: ["para_xsim", "dia_xsim"],
    desc: "Mean of the χ+ and χ− xSIM. Structural similarity only: lenient to the magnitude error anisotropy causes (the do-nothing null solve scores ~0.75 here), so it is not the ranking metric. Higher is better." },
};

// Display metadata for any column key, stored or derived; null for a key with neither.
function metricMeta(key) { return METRICS[key] || DERIVED_METRICS[key] || null; }

// Sort/rank value of a column key: |v − target| for a signed metric with an ideal value (see `target`
// above), else the value itself. Shown values still come from metricVal().
function metricRankVal(run, key) {
  const v = metricVal(run, key), t = (metricMeta(key) || {}).target;
  return v == null || t == null ? v : Math.abs(v - t);
}

// Value of any column key for a run: a derived key is the mean of its stored pair (null unless the
// whole pair is present), anything else is the stored field.
function metricVal(run, key) {
  const d = DERIVED_METRICS[key];
  if (!d) return val(run, key);
  const vs = d.from.map((k) => val(run, k));
  return vs.some((v) => v == null) ? null : vs.reduce((a, b) => a + b, 0) / vs.length;
}

// Resolve an ordered list of metric keys into the column descriptors a table renders:
// `label` the header text, `tip` its tooltip, `better` the sort direction, `grp` the reference tier.
// `grouped` = the table's own headings already name the source or reference, so each column takes
// its short label ("MSPE" under "χ+ paramagnetic") instead of the standalone one ("χ+ MSPE").
function metricColumns(keys, grouped) {
  return keys.map((k) => {
    const m = metricMeta(k) || {};
    return { key: k, label: (grouped && m.short) || m.label || k, tip: m.desc || "", better: m.better || "lower", grp: m.grp };
  });
}

// Column order for the two leaderboards that score something other than a single χ map against a
// single ground truth. Both resolve against the registry above via metricColumns().
const CHISEP_ORDER = [
  "split_rms_rw", "total_rms_rw", "split_rms", "total_rms",
  "avg_mspe", "para_mspe", "dia_mspe", "avg_ndt", "avg",
  "para_xsim", "para_nrmse", "para_nrmse_detrend", "para_correlation",
  "para_dgm_slope", "para_dgm_offset", "para_nrmse_dgm", "para_dgm_linearity", "para_nrmse_blood",
  "para_wm_excess", "para_calc_excess", "para_leak",
  "dia_xsim", "dia_nrmse", "dia_nrmse_detrend", "dia_correlation",
  "dia_wm_slope", "dia_wm_offset", "dia_dgm_slope", "dia_dgm_offset",
  "dia_fe_excess", "dia_calc_moment_dev", "dia_calc_streak", "dia_mev", "dia_leak",
  "runtime_s",
];
const INVIVO_ORDER = [
  "nrmse", "nrmse_detrend", "xsim", "correlation", "hfen",
  "nrmse_sti", "nrmse_detrend_sti", "xsim_sti", "correlation_sti", "hfen_sti",
];

const STAGE_LABEL = {
  "field-mapping": "Field mapping",
  bfr: "Background removal",
  dipole: "Dipole inversion",
  "bfr+dipole": "Background removal + dipole inversion",
  "unwrap+bfr": "Unwrapping + background removal",
  "end-to-end": "End-to-end",
  "chi-separation": "Source separation",
  "r2prime-generation": "R2′ estimation",
};

async function loadRuns() {
  // Like loadRegistry(): check res.ok before parsing. A 404/5xx body isn't JSON, and letting
  // res.json() throw leaves the caller with an opaque SyntaxError; throw a message every page can
  // render as its error state instead (each caller catches and shows it — no page may sit on
  // "Loading…" forever).
  // No cache:"no-store": Pages serves this with the same max-age=600 as the HTML that reads it, so
  // letting them age together is what we actually want. "no-store" re-downloaded 240 KB on every
  // navigation between results.html and submission.html, and could pair NEW data with cached OLD
  // code — the opposite of the guarantee the commit-stamped script URLs (pages.yml) exist to give.
  const res = await fetch("results/index.json");
  if (!res.ok) throw new Error(`could not load results/index.json (HTTP ${res.status})`);
  let runs = (await res.json()).runs || [];
  const algos = await loadAlgos();
  // Composed pipeline rows are stored with `name` == the raw "a+b+c" slug (pipeline.py). Present them
  // the readable way the harmonization view already does ("Laplacian field mapping → BFRnet → AMP-PE"),
  // using the algorithm manifest's display names, so every surface (leaderboard + submission title)
  // shows the same nice title. Display-only: the stored id/slug/combo are left untouched, so search,
  // deep links and matrix lookups keep working. A ground-truth field start drops its stage (matching
  // the stored slug, which omits "gt"); non-pipeline combos (χ-separation) have no +-name and pass through.
  const nm = new Map(algos.map((a) => [a.slug, a.name || a.slug]));
  const disp = (slug) => nm.get(slug) || slug;
  // Stages the scorer cannot score (brain-extraction: its output IS the mask) never get a metric, so
  // their rows are only ever DNF. pipeline.py no longer runs them; this drops the rows already stored.
  runs = runs.filter((r) => !UNSCORED_STAGES.has(r.stage));
  // A method flagged `hidden: true` in its algorithm.yml (a retired/parked submission — e.g. amp-pe,
  // whose original MATLAB build is superseded by the Rust port) keeps its stored results in index.json
  // so it can be revived, but is dropped from every results surface. Hide a run if it IS that method
  // (isolated) or if ANY stage of its composed pipeline is that method. Reversible: clear the flag.
  const hidden = new Set(algos.filter((a) => a.hidden).map((a) => a.slug));
  if (hidden.size) {
    runs = runs.filter((r) => {
      const c = r.combo || {};
      return !(hidden.has(r.slug) || hidden.has(c.field_mapping) || hidden.has(c.bfr) || hidden.has(c.dipole));
    });
  }
  for (const r of runs) {
    if (r.mode === "composed" && r.combo && typeof r.name === "string" && r.name.includes("+")) {
      const c = r.combo, segs = [];
      if (c.field_mapping && c.field_mapping !== "gt") segs.push(disp(c.field_mapping));
      if (c.bfr) segs.push(disp(c.bfr));
      if (c.dipole) segs.push(disp(c.dipole));
      if (segs.length > 1) { r.name = segs.join(" → "); continue; }
    }
    // A single-method row (an isolated run, or a composed run of one span) carries the name it was
    // SCORED under, which is a snapshot: index.json rows keep e.g. "TV (ADMM)" or "BFRnet" long after
    // algorithms.json settled on "TV-ADMM (QSM.rs)" / "BFRnet (ONNX)". Take the manifest's name so one
    // method reads the same on every surface — the same reason the composed chain above is rebuilt
    // from it. Unknown slugs (a method dropped from the manifest) keep whatever they were stored with.
    if (nm.has(r.slug)) r.name = nm.get(r.slug);
  }
  return runs;
}

// algorithms.json bundles the method manifest AND the dataset/phantom registry (a `datasets` block
// mirroring scripts/datasets.json): fetch it once and serve both from the same promise.
let _algoManifest = null;
async function loadAlgoManifest() {
  if (_algoManifest) return _algoManifest;
  _algoManifest = (async () => {
    try {
      const res = await fetch("algorithms.json");
      return await res.json();
    } catch (e) { return {}; }
  })();
  return _algoManifest;
}
async function loadAlgos() { return (await loadAlgoManifest()).algorithms || []; }
// Phantom registry: { <phantom-id>: { track, label, default, … } }. A run row's `phantom` field is
// one of these keys; a row WITHOUT the field was scored on its track's default phantom.
async function loadDatasets() { return (await loadAlgoManifest()).datasets || {}; }

// The harmonization cohorts, in display order (the first is the default): web/algorithms.json's
// `repro_groups` (scripts/repro_format.py REPRO_GROUPS via gen_manifest.py), each
//   { id, key, label, description, repro: "results/<stem>.json", regions: "results/<stem>_regions.json" }
// `id` is the registry `group` of the cohort's acquisitions, `key` its dataset key on results.html
// (?dataset=repro is the traveling heads). Each cohort is its own
// dataset: its own payloads, subjects, rankings and figures; nothing pools across cohorts. A manifest
// predating the field gets the one combined payload under the default cohort.
const REPRO_DEFAULT_GROUP = "harmonization";
async function loadReproGroups() {
  const g = (await loadAlgoManifest()).repro_groups;
  return Array.isArray(g) && g.length ? g
    : [{ id: REPRO_DEFAULT_GROUP, key: "repro", label: "Harmonization (2026)", description: "",
         repro: "results/repro.json", regions: "results/repro_regions.json" }];
}
// The cohort a registry entry belongs to (an entry without `group` is in the default cohort).
function reproGroupOf(entry) { return (entry && entry.group) || REPRO_DEFAULT_GROUP; }

// A cohort's harmonization payload: results/<stem>.json, a ~100 KB index (pair list, per-pipeline
// summary, rejections), plus its per-pair fit columns in results/<stem>_fits.bin (float32 [pipeline ×
// pair], <1 MB), both written by scripts/repro_eval.py; js/reproBin.js decodes them into the object
// the pages read (see reproFromIndex there). Read by BOTH the leaderboard's Harmonization datasets and
// the submission viewer's repro track, so one loader serves both — the two pages used to keep
// separately-drifting copies of this. The viewer needs only the summary, so the fit columns are
// fetched only for `{ fits: true }`; both calls share the one index download.
// Fetched off the critical path: each page kicks it off on idle (so the Harmonization tabs can appear
// on their own) and awaits it only where it genuinely needs the payload before it can render.
// Memoised per cohort on the PROMISE, not the result, so the idle prefetch and a user click that races
// it share a single download. {} is the tried-and-failed/empty sentinel, never null, so a consumer
// reading `.pipelines` without a guard cannot throw; the promise memo is what stops a refetch loop.
const _repro = new Map(), _reproFits = new Map(), _reproIndex = new Map();
// The decoded columns `fields` of a binary descriptor whose index was fetched from `url`. The hash goes
// on the URL so a browser/CDN cache can never pair a new index with an old .bin; the bytes are then
// checked against it too (where SubtleCrypto exists) so a stale or truncated file reads as missing
// rather than as wrong numbers.
async function loadReproColumns(url, desc, fields) {
  const base = url.slice(0, url.lastIndexOf("/") + 1), buffers = {};
  await Promise.all(reproBinFiles(desc, fields).map(async (f) => {
    const res = await fetch(base + f.file + "?v=" + f.sha256.slice(0, 16));
    if (!res.ok) throw new Error(`${f.file}: HTTP ${res.status}`);
    const buf = await res.arrayBuffer();
    if (window.crypto?.subtle) {
      const hex = [...new Uint8Array(await crypto.subtle.digest("SHA-256", buf))].map((b) => b.toString(16).padStart(2, "0")).join("");
      if (hex !== f.sha256) throw new Error(`${f.file} does not match ${url} (stale or truncated)`);
    }
    buffers[f.file] = buf;
  }));
  return reproDecodeColumns(desc, buffers, fields);
}
// The failure cases (results/failure_cases.json) as failureCases.js failureIndex: fetched once and
// shared by every page; an empty index when the file can't be read, so nothing is marked or masked.
let _failures = null;
function loadFailureCases() {
  _failures ||= (async () => {
    try {
      const res = await fetch("results/failure_cases.json");
      return failureIndex(res.ok ? await res.json() : {});
    } catch (e) { console.error(e); return failureIndex({}); }
  })();
  return _failures;
}
async function _reproGroup(group) {
  const gs = await loadReproGroups();
  return gs.find((g) => g.id === group) || gs[0];
}
// `group` is a cohort id (default: the first cohort, the traveling heads).
async function loadRepro({ fits = false, group } = {}) {
  const G = await _reproGroup(group), id = G.id;
  if (!_repro.has(id)) _repro.set(id, (async () => {
    let index;
    // Check res.ok before parsing, like loadRuns(): a 404/5xx body isn't JSON, and letting
    // res.json() throw would leave the caller with an opaque SyntaxError instead of an empty view.
    try {
      const res = await fetch(G.repro);
      index = res.ok ? await res.json() : {};
    } catch (e) { return {}; }
    if (!index || !index.fits) return {};
    // Failure cases the payload does not leave out yet are masked from the fit columns, which the
    // per-pipeline summary is then recomputed from: those columns are fetched up front even for the
    // summary-only viewer (until the payload is regenerated with them applied).
    const failures = await loadFailureCases();
    let data = null;
    if (reproFailuresPending(index, failures)) {
      try { data = reproFromIndex(index, await loadReproColumns(G.repro, index.fits, ["slope", "ba_bias_ppm"]), failures); }
      catch (e) { console.error(e); }
    }
    data ||= reproFromIndex(index, null, failures);
    data.group = data.group || id;
    _reproIndex.set(id, index);
    // Keep only pipelines whose every step is a live, visible method. The harvest (repro_eval.py) now
    // drops methods RETIRED from the manifest, so what's left to filter here are the ones deliberately
    // kept but hidden — a parked submission like the MATLAB amp-pe, whose data stays in the payload so
    // it can be revived. loadRuns() applies the same rule to the in-silico runs, and skipping it
    // doesn't just show a parked method: it lets its rows bleed into the axes that cross it (every
    // background-removal row is a pipeline ending in the DEFAULT dipole method, so a parked default
    // blanks the whole axis). The retired case is still handled, for a payload written before this.
    // Filtering HERE — the one place the payload enters the site — is what makes the rule hold on
    // every table, chart and finding of both pages. Each kept pipeline keeps its `row` into the fit
    // columns, so they need no filtering. loadAlgos() is itself memoised, so awaiting the manifest
    // costs nothing: both pages have already asked for it by the time this resolves.
    const algos = await loadAlgos();
    if (algos.length) {
      const live = new Set(algos.filter((a) => !a.hidden).map((a) => a.slug));
      data.pipelines = Object.fromEntries(
        Object.entries(data.pipelines).filter(([pipe]) => pipe.split("+").every((s) => live.has(s))));
    }
    return data;
  })());
  if (!fits) return _repro.get(id);
  if (!_reproFits.has(id)) _reproFits.set(id, (async () => {
    const data = await _repro.get(id);
    const index = _reproIndex.get(id);
    if (!index || data.fits) return data;
    try {
      const cols = await loadReproColumns(G.repro, index.fits, ["slope", "ba_bias_ppm"]);
      data.fits = reproFromIndex(index, cols, await loadFailureCases()).fits;
    } catch (e) { console.error(e); }   // no fits: the views render as empty rather than wrong
    return data;
  })());
  return _reproFits.get(id);
}
// A cohort's regional payload (results/<stem>_regions.json index + .bin, a float32 [pipeline ×
// acquisition × structure] grid of L/R-merged mean χ in ppb, written by scripts/gen_repro_regions.py),
// decoded by reproRegionsFromIndex. Only the harmonization Findings figures read it. Memoised per
// cohort like loadRepro(); { runs: {} } when unavailable.
const _reproRegions = new Map();
async function loadReproRegions({ group } = {}) {
  const G = await _reproGroup(group);
  if (_reproRegions.has(G.id)) return _reproRegions.get(G.id);
  _reproRegions.set(G.id, (async () => {
    try {
      const res = await fetch(G.regions);
      const index = res.ok ? await res.json() : null;
      if (!index || !index.values) return { runs: {}, nRuns: 0 };
      return reproRegionsFromIndex(index, await loadReproColumns(G.regions, index.values), await loadFailureCases());
    } catch (e) { console.error(e); return { runs: {}, nRuns: 0 }; }
  })());
  return _reproRegions.get(G.id);
}

// The Zenodo method registry (qsm_ci/registry.json), served alongside the site. Maps a method slug
// to its concept DOI + published versions, so pages can show a citable DOI per method.
let _registry = null;
async function loadRegistry() {
  if (_registry) return _registry;
  try {
    const res = await fetch("registry.json");
    _registry = res.ok ? await res.json() : {};
  } catch (e) { _registry = {}; }
  return _registry;
}
// Per-region descriptive stats for ONE run: { chi|para|dia: { labels: {id: name},
// recon: {id: {n, mean, std, median}}, truth: {…} } }. Stored per-run (results/<id>/regions.json),
// published to Hugging Face with the run's volumes and referenced by `run.regions_url`, exactly
// like resources.json/resources_url, so the all-runs regional data never bloats the committed
// index or git. Falls back to the local path for `python -m http.server` dev (the file is on disk
// after a local score/backfill, before it's published). Cached per run id; null when unavailable.
const _runRegions = new Map();
async function loadRunRegions(run) {
  if (!run || !run.id) return null;
  if (_runRegions.has(run.id)) return _runRegions.get(run.id);
  const url = run.regions_url || `results/${run.id}/regions.json`;
  const entry = await fetch(url, { cache: "no-store" })
    .then((r) => (r.ok ? r.json() : null)).catch(() => null);
  _runRegions.set(run.id, entry);
  return entry;
}

// Anatomical display order for those region ids: DGM nuclei → thalamus/GM/WM → fluid/vessel/lesion.
// Ids absent from a given dseg are skipped; unknown ids sort after these. Shared by the submission
// page's Regions tab and the leaderboard's regional figures so both read in the same order.
const REGION_ORDER = ["1", "2", "3", "4", "5", "6", "7", "9", "8", "10", "11", "16", "13", "14", "15"];

// { concept_doi, version_doi, version, url } for a slug, or null if unpublished.
function doiFor(registry, slug) {
  const e = registry && registry[slug];
  if (!e || !e.concept_doi) return null;
  const v = (e.versions && e.versions[e.latest]) || {};
  return { concept_doi: e.concept_doi, version_doi: v.version_doi || null,
           version: e.latest || null, url: "https://doi.org/" + e.concept_doi };
}

function val(run, key) { return run.metrics?.[key] ?? run[key]; }

// Gap-free sub-matrix for the combination matrices (rows × cols, `has(row, col)` = that cell has a
// value). Greedy: repeatedly drop the row or column with the most missing cells (ties: the one with
// fewer filled cells, so the fewest values are lost), recounting after each drop, until none are
// missing. Returns the kept rows/cols (input order) and what was hidden, in drop order.
function pruneIncomplete(rows, cols, has) {
  rows = rows.slice(); cols = cols.slice();
  const hiddenRows = [], hiddenCols = [];
  for (;;) {
    let worst = null;
    const consider = (kind, name, miss, fill) => {
      if (miss && (!worst || miss > worst.miss || (miss === worst.miss && fill < worst.fill))) worst = { kind, name, miss, fill };
    };
    rows.forEach((r) => { const f = cols.filter((c) => has(r, c)).length; consider("row", r, cols.length - f, f); });
    cols.forEach((c) => { const f = rows.filter((r) => has(r, c)).length; consider("col", c, rows.length - f, f); });
    if (!worst) break;
    const [list, hid] = worst.kind === "row" ? [rows, hiddenRows] : [cols, hiddenCols];
    list.splice(list.indexOf(worst.name), 1); hid.push(worst.name);
  }
  return { rows, cols, hiddenRows, hiddenCols };
}

// Robust [lo,hi] colour-scale window via Tukey fences: a few extreme outliers saturate at the ends
// instead of crushing everyone else into one colour. Shared by the leaderboard matrix and the
// submission-page metric ranks so their colouring matches. Falls back to min/max when too few points.
function robustRange(vals) {
  const s = vals.filter((v) => v != null && isFinite(v)).sort((a, b) => a - b);
  const n = s.length;
  if (n < 4) return [s[0] ?? 0, s[n - 1] ?? 1];
  const q = (p) => s[Math.min(n - 1, Math.max(0, Math.round(p * (n - 1))))];
  const q1 = q(0.25), q3 = q(0.75), iqr = q3 - q1;
  const lo = Math.max(s[0], q1 - 1.5 * iqr), hi = Math.min(s[n - 1], q3 + 1.5 * iqr);
  return lo < hi ? [lo, hi] : [s[0], s[n - 1]];
}
// Muted red → gold → sage for t in [0,1] (0 = worst, 1 = best): the combination-matrix heat scale.
function heatScale(t) {
  const stops = [[190, 107, 107], [196, 158, 96], [110, 168, 134]];
  const x = Math.max(0, Math.min(1, t)) * 2, i = Math.min(1, Math.floor(x)), f = x - i;
  const c = stops[i].map((a, k) => Math.round(a + (stops[i + 1][k] - a) * f));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
}
// Readable ink for text sitting ON one of those fills: dark on the light middle of the ramp, white
// on the darker ends. Takes the `rgb(r,g,b)` string the scales return, so callers hand back what
// they already built.
function heatText(rgb) {
  const c = rgb.match(/\d+/g).map(Number);
  const lum = (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) / 255;
  return lum > 0.62 ? "#1f2937" : "#fff";
}

// ---- harmonization (repro) acquisitions ------------------------------------------------------
// The repro track is many subjects, each scanned on one or more scanners with several protocols and
// runs, in independent cohorts (loadReproGroups). Every acquisition's {subject, scanner, protocol,
// run} comes from data (the cohort payload's `acquisitions`, else the registry block in
// algorithms.json): nothing here parses an acquisition id. This map only supplies display names and colours per scanner tag; an unknown tag falls back to
// the tag itself and a stable colour from the fallback palette.
const REPRO_SCANNER_META = {
  "site1-achieva":   { label: "Site 1 Achieva",  long: "Site 1 · Philips Achieva dStream · 3 T",   c: "#0d9488" },
  "site1-elition":   { label: "Site 1 Elition X", long: "Site 1 · Philips Ingenia Elition X · 3 T", c: "#65a30d" },
  "site5-mr750":     { label: "Site 5 MR750",    long: "Site 5 · GE Discovery MR750 · 3 T",        c: "#d97706" },
  "site5-prisma":    { label: "Site 5 Prisma Fit", long: "Site 5 · Siemens MAGNETOM Prisma Fit · 3 T", c: "#9333ea" },
  "site4-skyra":     { label: "Site 4 Skyra",    long: "Site 4 · Siemens MAGNETOM Skyra · 3 T",    c: "#dc2626" },
  "site6-ingenia":   { label: "Site 6 Ingenia",  long: "Site 6 · Philips Ingenia · 3 T",           c: "#0891b2" },
  "site2-prisma":    { label: "Site 2 Prisma Fit", long: "Site 2 · Siemens MAGNETOM Prisma Fit · 3 T",   c: "#be185d" },
  "site2-cimax":     { label: "Site 2 Cima.X",   long: "Site 2 · Siemens MAGNETOM Cima.X · 3 T",         c: "#4338ca" },
  "site2-skyra":     { label: "Site 2 Skyra Fit", long: "Site 2 · Siemens MAGNETOM Skyra Fit · 3 T",     c: "#7c2d12" },
  "site3-mr750w":    { label: "Site 3 MR750w",   long: "Site 3 · GE Discovery MR750w · 3 T",             c: "#b45309" },
  "site3-prisma":    { label: "Site 3 Prisma",   long: "Site 3 · Siemens MAGNETOM Prisma · 3 T",         c: "#047857" },
};
const REPRO_FALLBACK_COLOURS = ["#4f46e5", "#be123c", "#15803d", "#a16207", "#7c3aed", "#0e7490", "#c2410c", "#475569"];
function reproScannerLabel(tag) { return REPRO_SCANNER_META[tag]?.label || tag; }
function reproScannerLong(tag) { return REPRO_SCANNER_META[tag]?.long || tag; }
function reproScannerColour(tag) {
  if (REPRO_SCANNER_META[tag]) return REPRO_SCANNER_META[tag].c;
  let h = 0;
  for (let i = 0; i < String(tag).length; i++) h = (h * 31 + String(tag).charCodeAt(i)) >>> 0;
  return REPRO_FALLBACK_COLOURS[h % REPRO_FALLBACK_COLOURS.length];
}
function reproProtoLabel(p) { return String(p); }
function reproSubjectLabel(s) { return s; }
// id -> {subject, scanner, protocol, run} for every harmonization acquisition, in REGISTRY order
// (the order repro_eval.py pairs scanners in: each traveling head's home (Site 1) session
// first). `payload` is a cohort's repro or regions payload (either may carry
// `acquisitions`); registry entries fill in anything the payload lacks. With `group`, only that
// cohort's registry entries count, so one cohort's views never list another's acquisitions.
function reproAcquisitions(datasetsReg, payload, group) {
  const fromPayload = (payload && payload.acquisitions) || {};
  const out = {};
  const add = (id, v) => {
    if (!v || out[id] || !v.subject || !v.scanner || !v.protocol || !v.run) return;
    out[id] = { subject: v.subject, scanner: v.scanner, protocol: v.protocol, run: v.run };
  };
  for (const [id, v] of Object.entries(datasetsReg || {}))
    if (v.track === "repro" && (!group || reproGroupOf(v) === group)) add(id, fromPayload[id] || v);
  for (const [id, v] of Object.entries(fromPayload)) add(id, v);
  return out;
}
// Subjects in first-appearance order, and subject -> registration-target acquisition.
function reproSubjects(acqs) { return [...new Set(Object.values(acqs).map((a) => a.subject))]; }
function reproTargets(datasetsReg, payload, acqs, group) {
  const t = { ...((payload && payload.targets) || {}) };
  for (const [id, v] of Object.entries(datasetsReg || {}))
    if (v.track === "repro" && (!group || reproGroupOf(v) === group) && v.repro_target && v.subject && !t[v.subject]) t[v.subject] = id;
  for (const [id, a] of Object.entries(acqs || {})) if (!t[a.subject]) t[a.subject] = id;
  return t;
}

// Humanised duration: 3s · 1m 2s · 1h 4m 2s (matches the runtime style used across the leaderboard).
function fmtDuration(v) {
  if (v == null || !isFinite(v)) return "—";
  const s = Math.round(v);
  if (s < 60) return s + "s";
  const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
  return h ? `${h}h ${m}m ${sec}s` : `${m}m ${sec}s`;
}

// Humanised byte size for peak-memory cells: 986 MB · 1.2 GB · 14 GB (1 dp under 10 GB, else 0).
function fmtBytes(v) {
  if (v == null || !isFinite(v)) return "—";
  return v >= 1e9 ? (v / 1e9).toFixed(v >= 1e10 ? 0 : 1) + " GB" : Math.round(v / 1e6) + " MB";
}

function fmt(v, key) {
  if (v == null) return "—";
  if (key === "runtime_s") return fmtDuration(v);
  if (key === "mem_peak_bytes") return fmtBytes(v);
  const m = metricMeta(key) || { dp: 2, unit: "" };
  return Number(v).toFixed(m.dp) + (m.unit || "");
}

// Column keys present (non-null) in a set of runs, in preferred order (+ runtime).
function metricCols(runs) {
  const present = new Set();
  runs.forEach((r) => Object.entries(r.metrics || {}).forEach(([k, v]) => v != null && present.add(k)));
  const cols = PREFERRED.filter((k) => present.has(k));
  // Resource fields live at the top level (not under .metrics); append any that are present, in order.
  RESOURCE_COLS.forEach((k) => { if (runs.some((r) => r[k] != null)) cols.push(k); });
  return cols;
}

// ---- shared chrome ----------------------------------------------------------

function navLink(href, label, active) {
  const cls = active
    ? "text-emerald-600 dark:text-emerald-400 font-semibold"
    : "text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-100";
  return `<a href="${href}" class="text-sm ${cls} transition-colors">${label}</a>`;
}

function injectChrome() {
  const page = location.pathname.split("/").pop() || "index.html";
  const nav = document.getElementById("site-nav");
  if (nav) {
    nav.className = "sticky top-0 z-30 backdrop-blur bg-white/80 border-b border-gray-200 dark:bg-gray-950/80 dark:border-gray-800";
    const isDark = document.documentElement.classList.contains("dark");
    const GHLINK = `<a href="${GH}" class="text-gray-400 hover:text-gray-900 dark:hover:text-gray-100 transition-colors" title="GitHub">
            <svg width="20" height="20" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>
          </a>`;
    const links = [["index.html","Home"],["results.html","Results"],["parity.html","Parity"],["running.html","Run"],["submit.html","Submit"]];
    nav.innerHTML = `
      <div class="mx-auto max-w-6xl px-6 h-16 flex items-center justify-between gap-3">
        <a href="index.html" class="flex shrink-0 items-center gap-2.5">
          <svg width="26" height="26" viewBox="0 0 32 32" fill="none" aria-hidden="true" class="shrink-0">
            <defs><linearGradient id="ci-nav-g" x1="2" y1="2" x2="30" y2="30" gradientUnits="userSpaceOnUse">
              <stop stop-color="#34d399"/><stop offset="1" stop-color="#059669"/></linearGradient></defs>
            <rect x="1.5" y="1.5" width="29" height="29" rx="8" fill="url(#ci-nav-g)"/>
            <g transform="translate(4,4)" stroke="#fff" stroke-width="2.6" stroke-linecap="round">
              <path d="M6 19v-4"/><path d="M12 19V9"/><path d="M18 19V5"/></g>
          </svg>
          <span class="font-semibold text-gray-900 dark:text-gray-100 tracking-tight whitespace-nowrap">QSM-CI</span>
        </a>
        <div class="flex items-center gap-6">
          <div class="hidden items-center gap-6 md:flex">
            ${links.map(([h,l]) => navLink(h, l, page === h)).join("")}
          </div>
          <button onclick="toggleTheme()" class="text-gray-400 hover:text-gray-900 dark:hover:text-gray-100 transition-colors" title="Toggle theme">${isDark ? SUN : MOON}</button>
          ${GHLINK}
          <button onclick="toggleNav()" class="text-gray-500 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-100 transition-colors md:hidden" title="Menu" aria-label="Menu">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
          </button>
        </div>
      </div>
      <div id="nav-mobile" class="hidden border-t border-gray-200 px-6 py-2 dark:border-gray-800 md:hidden">
        ${links.map(([h,l]) => `<a href="${h}" class="block rounded-lg px-2 py-2.5 text-sm ${page===h ? "font-semibold text-emerald-600 dark:text-emerald-400" : "text-gray-600 hover:bg-gray-50 dark:text-gray-300 dark:hover:bg-gray-900"}">${l}</a>`).join("")}
      </div>`;
  }
  const footer = document.getElementById("site-footer");
  if (footer) {
    footer.className = "border-t border-gray-200 mt-20 dark:border-gray-800";
    footer.innerHTML = `
      <div class="mx-auto max-w-6xl px-6 py-10 text-sm text-gray-500 dark:text-gray-400 flex flex-col sm:flex-row justify-between gap-4">
        <p>QSM-CI: a benchmarking platform for Quantitative Susceptibility Mapping.</p>
        <p><a href="${GH}" class="text-emerald-600 hover:underline">github.com/QSMxT/QSM-CI</a></p>
      </div>`;
  }
}

document.addEventListener("DOMContentLoaded", injectChrome);

// Exposed for module scripts (e.g. the NiiVue viewer, which must be a module for `import`).
window.QSM = { GH, METRICS, METRIC_ORDER, STAGE_LABEL, loadRuns, loadAlgos, loadDatasets, loadRegistry, loadRepro, loadReproRegions, loadReproGroups, loadFailureCases, reproGroupOf, loadRunRegions, doiFor, val, fmt, fmtDuration, fmtBytes, metricCols, metricMeta, metricVal, metricColumns, robustRange, heatScale, heatText, REGION_ORDER,
  reproScannerLabel, reproScannerLong, reproScannerColour, reproProtoLabel, reproSubjectLabel, reproAcquisitions, reproSubjects, reproTargets };
