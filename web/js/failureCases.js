// Failure cases (results/failure_cases.json, documented in scripts/failure_cases.py): single
// pipeline × acquisition results known to be wrong for a stated reason. The site keeps them, flags
// them (a red note on the result's own page, a pink outline on links to it) and leaves them out of
// every pooled statistic (reproBin.js masks them out of a payload written before they were listed).
// Pure functions (no DOM) so the tests can run them under node; app.js does the fetching.

// The page-side index of a failure-case document:
//   { byKey: Map("<pipeline>|<acquisition>" -> case), byPipe: { pipeline: [case] }, n }
// where a case is { pipeline, acquisition, reason, label, explanation, note }.
function failureIndex(doc) {
  const reasons = doc?.reasons || {}, byKey = new Map(), byPipe = {};
  for (const c of doc?.cases || []) {
    if (!c?.pipeline || !c?.acquisition) continue;
    const r = reasons[c.reason] || {};
    const f = { pipeline: c.pipeline, acquisition: c.acquisition, reason: c.reason,
                label: r.label || c.reason || "Failure case", explanation: r.explanation || "", note: c.note || "" };
    byKey.set(c.pipeline + "|" + c.acquisition, f);
    (byPipe[c.pipeline] ||= []).push(f);
  }
  return { byKey, byPipe, n: byKey.size };
}

// The failure case of one result, or null.
function failureOf(idx, pipe, acq) { return idx?.byKey?.get(pipe + "|" + acq) || null; }

// A pipeline's failure cases on the acquisitions `acqs` ({id: …} or a Set; all when omitted).
function failuresOfPipeline(idx, pipe, acqs) {
  const all = idx?.byPipe?.[pipe] || [];
  if (!acqs) return all;
  const has = acqs instanceof Set ? (a) => acqs.has(a) : (a) => Object.prototype.hasOwnProperty.call(acqs, a);
  return all.filter((f) => has(f.acquisition));
}

if (typeof module === "object" && module.exports)
  module.exports = { failureIndex, failureOf, failuresOfPipeline };
