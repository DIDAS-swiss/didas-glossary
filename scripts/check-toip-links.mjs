#!/usr/bin/env node
/**
 * Every term states its relationship to the ToIP Main Glossary, in one place.
 *
 *     node scripts/check-toip-links.mjs
 *
 * The glossary federates with ToIP, and the three-tier rule in GOVERNANCE.md
 * turns on one question per term: is this term in the ToIP Main Glossary? The
 * answer belongs in the term file, where a reader meets it, and it belongs in
 * the same place in every file so a reader knows where to look.
 *
 * The convention is one line per term, immediately before the language
 * equivalents:
 *
 *     ~ Relation to ToIP: equivalent with Swiss extension — [[xref: toip-glossary, credential]]
 *     ~ Relation to ToIP: related but not equivalent — [[xref: toip-glossary, trust-domain]]
 *     ~ Relation to ToIP: no equivalent term. The nearest concept is
 *       [[xref: toip-glossary, revocation]], which ...
 *
 * "no equivalent term" is a finding rather than an omission: it is what makes
 * a Tier 3 definition defensible, so the file has to say it out loud.
 *
 * This checks four things:
 *
 *   1. every term file carries exactly one ToIP reference line
 *   2. every [[xref: toip-glossary, X]] resolves to a cached upstream
 *      definition, so the rendered link is not dead
 *   3. every [[ref: X]] resolves to a term defined in this glossary
 *   4. no term links to glossary.trustoverip.org by URL, because an [[xref:]]
 *      is tracked by the federation workflow and a pasted URL is not
 *
 * It also enforces the normative scope separation (GOVERNANCE.md):
 *
 *   5. EU-framework vocabulary (eIDAS, ARF, EUDI, Wallet Unit, WSCA/WSCD,
 *      EAA/QEAA/PuB-EAA) appears only inside a labelled mapping paragraph
 *      starting "~ Relation to eIDAS/ARF:" — except in an entry that records
 *      an EU term and declares "~ Normative space: eIDAS 2 / EU ARF", which
 *      must instead state that none of it applies in the swiyu context
 *   6. every such mapping paragraph classifies the relationship (equivalent /
 *      narrower / broader / related but not equivalent) and carries a
 *      does-not-imply sentence, so the mapping cannot become a silent import
 *   7. a paragraph with normative force (**MUST** / **SHOULD** / **MAY**)
 *      cites a Swiss source in the same paragraph — a swiyu-admin-ch.github.io
 *      link, a BGEID article or a Fedlex reference — because only Swiss law
 *      and the Swiss Profiles can carry swiyu statements
 *
 * It also reports, without failing, two patterns that EDITORIAL_POLICY.md
 * excludes (§2, §3) in the term files and the other spec/*.md pages:
 *
 *   8. an expression from the policy's list of prohibited expressions; the
 *      policy allows one where it has a specific technical meaning, so the
 *      editor decides
 *   9. the letter ß, which Swiss standard German replaces with ss; a
 *      quotation of a non-Swiss source may keep it
 *
 * Exit code 0 means checks 1 to 7 hold. Exit code 1 lists what does not.
 */

import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const TERMS_DIR = join(ROOT, 'spec', 'terms-definitions');
const XREFS = join(ROOT, 'output', 'xrefs-data.json');

const MARKER = '~ Relation to ToIP:';
// The 2026-09-13 precision pass replaced the original '~ ToIP reference:' with
// this wording, which carries the tier judgement in the line itself. The old
// spelling is still recognised so a stale term file is reported as the wrong
// marker rather than as a missing one.
const LEGACY_MARKER = '~ ToIP reference:';

function cachedTerms() {
  if (!existsSync(XREFS)) return null;
  const data = JSON.parse(readFileSync(XREFS, 'utf8'));
  return new Set((data.xrefs ?? []).map((x) => x.term));
}

function localAliases(files) {
  // A [[ref:]] may name any alias from any [[def:]], so collect them all.
  const aliases = new Set();
  for (const { text } of files) {
    const def = text.match(/\[\[def:\s*([^\]]+)\]\]/);
    if (!def) continue;
    for (const alias of def[1].split(',')) aliases.add(alias.trim().toLowerCase());
  }
  return aliases;
}

const files = readdirSync(TERMS_DIR)
  .filter((name) => name.endsWith('.md'))
  .sort()
  .map((name) => ({ name, text: readFileSync(join(TERMS_DIR, name), 'utf8') }));

if (files.length === 0) {
  console.error(`No term files found in ${TERMS_DIR}. Is this the repository root?`);
  process.exit(1);
}

const cache = cachedTerms();
const aliases = localAliases(files);
const problems = [];
let withReference = 0;
let noEquivalent = 0;

for (const { name, text } of files) {
  const lines = text.split('\n');
  const markers = lines.filter((line) => line.startsWith(MARKER));
  const legacy = lines.filter((line) => line.startsWith(LEGACY_MARKER));

  if (markers.length === 0 && legacy.length > 0) {
    problems.push(
      `${name}: uses the old marker "${LEGACY_MARKER}". The convention is now ` +
        `"${MARKER}", which states the relation as well as naming the term`
    );
  } else if (markers.length === 0) {
    problems.push(
      `${name}: no ToIP relation line. Add "${MARKER} equivalent with Swiss extension — ` +
        `[[xref: toip-glossary, <term>]]", "${MARKER} related but not equivalent — …", or ` +
        `"${MARKER} no equivalent term." when the ToIP Main Glossary has none`
    );
  } else if (markers.length > 1) {
    problems.push(`${name}: ${markers.length} ToIP relation lines; there should be one`);
  } else {
    withReference += 1;
    if (/no equivalent term/.test(markers[0])) noEquivalent += 1;
  }

  if (text.includes('glossary.trustoverip.org')) {
    problems.push(
      `${name}: links to glossary.trustoverip.org by URL. Use [[xref: toip-glossary, <term>]], ` +
        `which the federation workflow keeps current`
    );
  }

  for (const [, term] of text.matchAll(/\[\[xref:\s*toip-glossary,\s*([^\]]+)\]\]/g)) {
    const key = term.trim();
    if (cache === null) continue;
    if (!cache.has(key)) {
      problems.push(
        `${name}: xref to ToIP "${key}", which is not in output/xrefs-data.json. ` +
          `Run \`npm run xrefs\` so the rendered link resolves`
      );
    }
  }

  for (const [, ref] of text.matchAll(/\[\[ref:\s*([^\]]+)\]\]/g)) {
    const key = ref.trim().toLowerCase();
    if (!aliases.has(key) && !aliases.has(key.replace(/s$/, ''))) {
      problems.push(`${name}: [[ref: ${ref.trim()}]] names no term defined in this glossary`);
    }
  }

  // Normative scope separation (GOVERNANCE.md). Paragraphs are the '~ ' lines.
  const EU_MARKER = '~ Relation to eIDAS/ARF:';
  const EU_VOCAB = /\beIDAS\b|\bARF\b|\bEUDI\b|Wallet Unit|\bWSCA\b|\bWSCD\b|\bQEAA\b|\bPuB-EAA\b|\bEAA\b/;
  const NORMATIVE = /\*\*(MUST|SHOULD|MAY)( NOT)?\*\*/;
  const SWISS_SOURCE = /swiyu-admin-ch\.github\.io|BGEID|fedlex\.admin\.ch|Swiss Profile|Trust Protocol 2\.0/;
  // An entry that records an EU-framework term (EAA, QEAA, …) declares itself
  // with a "~ Normative space: eIDAS 2 / EU ARF" paragraph. Such an entry may
  // use EU vocabulary throughout, but must say that none of it applies in the
  // swiyu context.
  const EU_SPACE = '~ Normative space: eIDAS 2 / EU ARF';
  const isEuEntry = lines.some((line) => line.startsWith(EU_SPACE));
  if (isEuEntry && !/does not make eIDAS or ARF requirements applicable in the swiyu context/.test(text)) {
    problems.push(
      `${name}: declared as an eIDAS 2 / EU ARF entry but has no does-not-imply sentence ` +
        `("… does not make eIDAS or ARF requirements applicable in the swiyu context")`
    );
  }
  for (const line of lines) {
    if (!line.startsWith('~ ')) continue;
    const isMapping = line.startsWith(EU_MARKER);
    if (isMapping) {
      if (!/equivalent|narrower|broader|related but not equivalent/.test(line)) {
        problems.push(
          `${name}: the eIDAS/ARF mapping line does not classify the relationship ` +
            `(equivalent / narrower / broader / related but not equivalent)`
        );
      }
      if (!/does not make|not applicable in the swiyu context/i.test(line)) {
        problems.push(
          `${name}: the eIDAS/ARF mapping line has no does-not-imply sentence ` +
            `("… does not make eIDAS or ARF requirements applicable in the swiyu context")`
        );
      }
    } else if (!isEuEntry && EU_VOCAB.test(line)) {
      problems.push(
        `${name}: EU-framework vocabulary outside the labelled mapping line. Move it into ` +
          `a paragraph starting "${EU_MARKER}" — EU concepts enter only as classified ` +
          `interoperability mapping, never as part of a swiyu statement`
      );
    }
    if (NORMATIVE.test(line) && !SWISS_SOURCE.test(line)) {
      problems.push(
        `${name}: normative wording (MUST/SHOULD/MAY) in a paragraph without a Swiss source. ` +
          `Only Swiss law and the Swiss Profiles carry swiyu statements — cite the ` +
          `swiyu-admin-ch.github.io section or the BGEID article in the same paragraph`
      );
    }
  }
}

// Editorial notes (EDITORIAL_POLICY.md §2, §3). Reported, never fatal.
const PROHIBITED = [
  'seamless interoperability', 'robust ecosystem', 'transformative potential',
  'unlock value', 'empower stakeholders', 'foster collaboration', 'pave the way',
  'bridge the gap', 'navigate complexity', 'game-changing', 'groundbreaking',
  'holistic approach', 'future-proof', 'at its core', 'in an increasingly digital world',
  'a critical enabler', 'a fundamental building block', 'a paradigm shift',
  'the cornerstone of trust',
];
const SPEC_DIR = join(ROOT, 'spec');
const pages = [
  ...files.map(({ name, text }) => ({ name, text })),
  ...readdirSync(SPEC_DIR)
    .filter((f) => f.endsWith('.md'))
    .map((f) => ({ name: `spec/${f}`, text: readFileSync(join(SPEC_DIR, f), 'utf8') })),
];
const editorialNotes = [];
for (const { name, text } of pages) {
  const lower = text.toLowerCase();
  for (const phrase of PROHIBITED) {
    if (lower.includes(phrase)) {
      editorialNotes.push(`${name}: "${phrase}" is on the list of prohibited expressions ` +
        `(EDITORIAL_POLICY.md §3); keep it only where it has a specific technical meaning`);
    }
  }
  if (text.includes('ß')) {
    editorialNotes.push(`${name}: contains "ß"; Swiss standard German uses "ss" ` +
      `(EDITORIAL_POLICY.md §2), except in a quotation of a non-Swiss source`);
  }
}

if (cache === null) {
  problems.push('output/xrefs-data.json is missing, so ToIP references could not be checked');
}

console.log(`${files.length} terms, ${withReference} with a ToIP relation line ` +
  `(${noEquivalent} recording no upstream equivalent)`);

if (editorialNotes.length > 0) {
  console.log();
  console.log(`${editorialNotes.length} editorial note(s), not failing the check:`);
  for (const note of editorialNotes) console.log(`  - ${note}`);
}

if (problems.length > 0) {
  console.log();
  console.log(`${problems.length} problem(s):`);
  for (const problem of problems) console.log(`  - ${problem}`);
  process.exit(1);
}

console.log('Every term states its relationship to the ToIP Main Glossary, and the normative scope separation holds.');
