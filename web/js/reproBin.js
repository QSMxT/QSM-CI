// Readers for the harmonization payloads' binary columns (written by scripts/repro_format.py, which
// documents the layout): a small JSON index carries a descriptor
//   { dtype: "<f4", shape, decimals: {field: dp}, files: [{ file, fields, bytes, sha256 }] }
// and each file holds one C-order little-endian float32 block of `shape` per field, NaN = no value.
// The stored values are rounded decimals, so they are rounded back here: a value then equals the
// double the old JSON payload parsed to, bit for bit, and every table and figure renders as before.
// Pure functions (no DOM) so tests/test_web_repro_bin.py can run them under node; app.js does the
// fetching and memoising. Needs failureCases.js loaded first (under node: required below).

if (typeof module === "object" && module.exports && typeof failuresOfPipeline === "undefined")
  ({ failureOf, failuresOfPipeline } = require("./failureCases.js"));

// The files of `desc` that hold any of `fields` (all files when fields is omitted).
function reproBinFiles(desc, fields) {
  return (desc?.files || []).filter((f) => !fields || f.fields.some((x) => fields.includes(x)));
}

// { field: Float64Array } from { file name: ArrayBuffer }. Throws when a buffer does not match its
// descriptor, which is what a stale or truncated .bin next to a newer index looks like.
function reproDecodeColumns(desc, buffers, fields) {
  if (desc.dtype !== "<f4") throw new Error(`unsupported dtype ${desc.dtype}`);
  const n = desc.shape.reduce((a, d) => a * d, 1), out = {};
  const le = new Uint8Array(new Uint16Array([1]).buffer)[0] === 1;
  for (const f of reproBinFiles(desc, fields)) {
    const buf = buffers[f.file];
    if (!buf || buf.byteLength !== f.bytes || f.bytes !== 4 * n * f.fields.length)
      throw new Error(`${f.file}: ${buf ? buf.byteLength : 0} bytes, the index expects ${f.bytes}`);
    const view = new DataView(buf);
    f.fields.forEach((field, k) => {
      if (fields && !fields.includes(field)) return;
      const d = typeof desc.decimals === "object" ? desc.decimals?.[field] : desc.decimals;
      const src = le ? new Float32Array(buf, 4 * n * k, n) : null, col = new Float64Array(n);
      if (d == null) for (let i = 0; i < n; i++) col[i] = src ? src[i] : view.getFloat32(4 * (n * k + i), true);
      else {
        const s = 10 ** d;
        for (let i = 0; i < n; i++) col[i] = Math.round((src ? src[i] : view.getFloat32(4 * (n * k + i), true)) * s) / s;
      }
      out[field] = col;
    });
  }
  return out;
}

// The pipeline payload the pages read, from one harmonization cohort's results/<stem>.json (repro.json
// for the traveling heads) + the decoded fit columns (or none:
// the submission page needs only the per-pipeline summary). Shape:
//   { group, targets, acquisitions, comparisons, exclusion_rules,
//     pairs: [{class, group, key, a, b}], nPairs,
//     pipelines: { id: { row, <summary fields>, rejected: [{class, group, pair, why, …}],
//                        failures: [case on this cohort's acquisitions] } },
//     fits: { slope, ba_bias_ppm, abs_slope_dev } }   // Float64Array [row * nPairs + pair], NaN = no fit
// `row` indexes the fit columns; dropping a pipeline from `pipelines` leaves the columns untouched.
//
// `failures` (failureCases.js failureIndex) marks each pipeline's failure cases. A case the payload
// does not list as applied (`failure_cases`, written by repro_eval.py) is masked here instead, so the
// site is right before the payload is regenerated: its pairs lose their fit and the pipeline's
// summary is recomputed from the pairs left, exactly as repro_eval.py would write it. That needs the
// fit columns; without them such a pipeline is flagged `failuresPending` (reproFailuresPending says
// whether to fetch them).
function reproFromIndex(index, cols, failures) {
  const pairs = index.pairs || [], nPairs = pairs.length, summary = index.summary || {}, rej = index.rejected || {};
  const acqs = index.acquisitions || {};
  const pipelines = {};
  (index.pipelines || []).forEach((id, row) => {
    const node = { row };
    for (const [f, vals] of Object.entries(summary)) node[f] = vals[row];
    node.failures = failures ? failuresOfPipeline(failures, id, acqs) : [];
    let rejected = rej[id] || [];
    const pending = _pendingFailures(index, id, node.failures);
    if (pending.length && cols) rejected = _maskFailures(node, row, pairs, cols, rejected, pending);
    else if (pending.length) node.failuresPending = true;
    node.rejected = rejected.map(({ pair, ...r }) =>
      ({ class: pairs[pair].class, group: pairs[pair].group, pair: pairs[pair].key, ...r }));
    pipelines[id] = node;
  });
  const out = { group: index.group, targets: index.targets, acquisitions: index.acquisitions, comparisons: index.comparisons,
                exclusion_rules: index.exclusion_rules, pairs, nPairs, pipelines };
  if (cols) {
    // |a−1| is not stored: it is the slope's distance from 1, to the slope's own 4 decimals.
    const s = cols.slope, abs = new Float64Array(s.length);
    for (let i = 0; i < s.length; i++) abs[i] = _absDev(s[i]);
    out.fits = { ...cols, abs_slope_dev: abs };
  }
  return out;
}
const _absDev = (s) => Math.round(Math.abs(s - 1) * 1e4) / 1e4;
const _round4 = (x) => Math.round(x * 1e4) / 1e4;
// A pipeline's failure cases the payload has not already left out.
function _pendingFailures(index, id, cases) {
  if (!cases.length) return [];
  const applied = new Set((index.failure_cases || []).filter((c) => c.pipeline === id).map((c) => c.acquisition));
  return cases.filter((f) => !applied.has(f.acquisition));
}
// Whether any pipeline of this payload has failure cases only the fit columns can mask.
function reproFailuresPending(index, failures) {
  if (!failures?.n) return false;
  const acqs = index.acquisitions || {};
  return (index.pipelines || []).some((id) => _pendingFailures(index, id, failuresOfPipeline(failures, id, acqs)).length > 0);
}
// Drop every pair of pipeline `row` with a `pending` failure case on either side (in place, in every
// fit column), move it from wherever it was counted to `n_failure`, and recompute the per-class
// summary the way repro_eval.py write_fits does. Returns the rejections left.
function _maskFailures(node, row, pairs, cols, rejected, pending) {
  const bad = new Set(pending.map((f) => f.acquisition)), nPairs = pairs.length;
  const rejPairs = new Set(rejected.map((r) => r.pair)), masked = new Set();
  let wasRejected = 0, wasNoRecon = 0;
  pairs.forEach((p, j) => {
    if (!bad.has(p.a) && !bad.has(p.b)) return;
    const k = row * nPairs + j, s = cols.slope[k];
    masked.add(j);
    if (rejPairs.has(j)) wasRejected++;
    else if (s !== s) wasNoRecon++;
    for (const col of Object.values(cols)) col[k] = NaN;
  });
  const devs = {};
  pairs.forEach((p, j) => {
    const s = cols.slope[row * nPairs + j];
    if (s === s) (devs[p.class] ||= []).push(_absDev(s));
  });
  for (const cls of ["test_retest", "inter_scanner", "inter_protocol"]) {
    const d = (devs[cls] || []).sort((a, b) => a - b), m = d.length >> 1;
    node[`${cls}_median_abs_slope_dev`] = d.length ? _round4(d.length % 2 ? d[m] : (d[m - 1] + d[m]) / 2) : null;
    node[`${cls}_mean_abs_slope_dev`] = d.length ? _round4(d.reduce((a, c) => a + c, 0) / d.length) : null;
    node[`${cls}_n_pairs`] = d.length;
  }
  node.n_rejected = (node.n_rejected || 0) - wasRejected;
  node.n_no_recon = (node.n_no_recon || 0) - wasNoRecon;
  node.n_failure = (node.n_failure || 0) + masked.size;
  return rejected.filter((r) => !masked.has(r.pair));
}

// The regional payload from a cohort's results/<stem>_regions.json + its decoded grid:
//   { group, targets, acquisitions, structures, si: {structure: index}, nRuns,
//     runs: { pipeline: { acq: Float64Array(structures) } } }   // only runs with any value; NaN = none
// Each run is a view onto one grid row, so indexing it costs no copy. A failure case (`failures`,
// failureCases.js) is left out, as gen_repro_regions.py leaves it out of a regenerated payload.
function reproRegionsFromIndex(index, cols, failures) {
  const S = index.structures || [], A = index.acqs || [], ns = S.length, v = cols.chi_ppb, runs = {};
  let nRuns = 0;
  (index.pipelines || []).forEach((p, i) => {
    A.forEach((a, j) => {
      if (failureOf(failures, p, a)) return;
      const base = (i * A.length + j) * ns;
      for (let k = 0; k < ns; k++) if (v[base + k] === v[base + k]) {
        (runs[p] ||= {})[a] = v.subarray(base, base + ns);
        nRuns++;
        break;
      }
    });
  });
  return { group: index.group, targets: index.targets, acquisitions: index.acquisitions, structures: S,
           si: Object.fromEntries(S.map((s, k) => [s, k])), runs, nRuns };
}

if (typeof module === "object" && module.exports)
  module.exports = { reproBinFiles, reproDecodeColumns, reproFromIndex, reproFailuresPending, reproRegionsFromIndex };
