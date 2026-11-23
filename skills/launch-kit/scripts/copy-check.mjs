// Launch copy gate: counts each field against where its platform cuts it off, and scans for tells.
// Usage (from the product repo): node ~/.claude/skills/launch-kit/scripts/copy-check.mjs launch/copy.md
// copy.md holds one "## <Field>" heading per field below (SKILL step 7); every X heading is read, and a thread's posts split by "---".
// Limits as of November 2026 (references/deliverables.md owns them; intake re-checks and updates both):
//   X post        280 per post (each URL counts as 23)                   FAIL past it
//   PH tagline    60                                                       FAIL past it
//   Email subject about 40 show on a phone                                WARN past it; the point must sit in the first 40
//   Launch post   600 to 900 words                                         FAIL outside
// Every field: banned phrases (landing-page's references/rubric.md list, same regex as its check.mjs) WARN; an em dash FAILs (writing-style).
// A missing Launch post FAILs, since step 7 always writes one; other missing fields are listed as skipped.
// Prints PASS / WARN / FAIL per check and the text that shows before each cut. Exit 0 clean, 1 on a FAIL,
// 2 when it couldn't run (no file, no known heading), which is a failure too.

import fs from 'node:fs';

const file = process.argv[2];
if (!file || !fs.existsSync(file)) {
  console.error('usage: node copy-check.mjs <launch/copy.md>');
  process.exit(2);
}

const sections = {};
let current = null;
for (const line of fs.readFileSync(file, 'utf8').split('\n')) {
  const h = line.match(/^##\s+(.+?)\s*$/);
  if (h) { current = h[1].toLowerCase(); sections[current] = []; continue; }
  if (current) sections[current].push(line);
}
const get = (re) => {
  const keys = Object.keys(sections).filter((k) => re.test(k));
  return keys.length ? keys.map((k) => sections[k].join('\n').trim()).join('\n---\n') : null;
};

const results = [];
const check = (ok, name, detail = '', soft = false) =>
  results.push({ status: ok ? 'PASS' : soft ? 'WARN' : 'FAIL', name, detail });
const xLength = (s) => [...s.replace(/https?:\/\/\S+/g, 'x'.repeat(23))].length;
const words = (s) => s.split(/\s+/).filter(Boolean).length;

const fields = {
  'X post': get(/^x\b/),
  'Product Hunt tagline': get(/tagline/),
  'Email subject': get(/subject/),
  'Launch post': get(/^launch post/),
  'Product Hunt first comment': get(/first comment/),
  'Email body': get(/^email( body)?$/),
};
if (Object.values(fields).every((v) => v === null)) {
  console.error(`no known "## " headings in ${file}: expected ${Object.keys(fields).join(', ')}`);
  process.exit(2);
}

if (fields['X post'] !== null) {
  fields['X post'].split(/^\s*---\s*$/m).map((p) => p.trim()).filter(Boolean).forEach((p, i) => {
    const n = xLength(p);
    check(n <= 280, `X post ${i + 1}: ${n}/280`);
  });
}
if (fields['Product Hunt tagline'] !== null) {
  const n = [...fields['Product Hunt tagline']].length;
  check(n <= 60, `Product Hunt tagline: ${n}/60`);
}
if (fields['Email subject'] !== null) {
  const s = fields['Email subject'];
  const n = [...s].length;
  check(n <= 40, `Email subject: ${n}/40`, n > 40 ? `a phone shows "${[...s].slice(0, 40).join('')}"; the point has to be in it` : '', true);
}
check(fields['Launch post'] !== null, 'Launch post present');
if (fields['Launch post'] !== null) {
  const n = words(fields['Launch post']);
  check(n >= 600 && n <= 900, `Launch post: ${n} words (600 to 900)`);
}

const banned = /\b(revolutioni[sz]e\w*|supercharge\w*|seamless(ly)?|effortless(ly)?|unlock\w*|unleash\w*|elevate\w*|empower\w*|harness the power|cutting-edge|next-generation|world-class|game-chang\w*|transform your workflow|take it to the next level|all-in-one platform|built for the future)\b/gi;
for (const [name, text] of Object.entries(fields)) {
  if (text === null) continue;
  const hits = [...new Set((text.match(banned) || []).map((m) => m.toLowerCase()))];
  check(hits.length === 0, `${name}: no banned phrases`, hits.join(', '), true);
  const dashes = (text.match(/—/g) || []).length;
  check(dashes === 0, `${name}: no em dashes`, dashes ? `${dashes} found` : '');
}

for (const r of results) console.log(`${r.status}  ${r.name}${r.detail ? `  (${r.detail})` : ''}`);
const missing = Object.entries(fields).filter(([, v]) => v === null).map(([k]) => k);
if (missing.length) console.log(`skipped (no heading): ${missing.join(', ')}`);
process.exit(results.some((r) => r.status === 'FAIL') ? 1 : 0);
