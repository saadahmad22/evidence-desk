export const meta = {
  name: 'coverage-worker',
  description: 'One knowledge-map pass: research each claimed task (domain map, company profile, card batch, theme scan), adversarially verify it, apply fixes',
  phases: [
    { title: 'Research', detail: 'one researcher per claimed task writes its file(s)' },
    { title: 'Verify', detail: 'an adversarial verifier re-loads the sources and hunts for gaps' },
    { title: 'Fix', detail: 'apply or rebut every issue; mark verified only when clean' },
  ],
}
// reasoning.coverage-worker (DESIGN.md §1.1, §2.4, §8.2). Interactive (R2) only: run it from a session the operator
// attends, never from a scheduled routine. It writes map files under the map's root; its output is leads (leads_only),
// never a run table.
// args: {
//   tasks:          claimed queue tasks (map_queue.py claim prints them);
//   root:           the map's runtime root, absolute (a fork's data/input.coverage-map/);
//   module_dir:     the input.coverage-map module folder, absolute (its README is the schema, its src/ the validator);
//   run_id, today:  this pass's id and date (YYYY-MM-DD), resolved once by the caller;
//   sec_user_agent: the operator's own SEC_USER_AGENT value (name and contact address); refused without it;
//   criteria_refs:  optional, absolute path of a JSON file {<ticker>: {<set-id>@<version>: <status ref>}} the fork computed;
//   interactive:    true, set by the operator's own session; refused otherwise;
// }
// The Workflow tool loads a script only from the session's folders: pass this file's text inline as `script` if needed.
const CAP = 4   // instruments per agent task (invariant 2)
if (args.interactive !== true) throw new Error('REFUSED: the coverage worker runs interactive (R2) only; pass interactive: true from a session you attend, never from a routine')
const UA = String(args.sec_user_agent || '').trim()
if (!UA || !UA.includes('@')) throw new Error('REFUSED: sec_user_agent is not set or has no contact address; pass your own SEC_USER_AGENT value (there is no default)')
for (const k of ['root', 'module_dir', 'run_id', 'today']) if (!args[k]) throw new Error(`REFUSED: args.${k} is required`)
if (!/^\d{4}-\d{2}-\d{2}$/.test(args.today)) throw new Error('REFUSED: args.today must be YYYY-MM-DD')
for (const t of args.tasks || []) {
  const n = t.type === 'cards' ? ((t.seed && t.seed.tickers) || []).length : 0
  if (n > CAP) throw new Error(`REFUSED: task ${t.id} holds ${n} instruments; at most ${CAP} per agent task`)
}
const ROOT = args.root, MOD = args.module_dir, RUN = args.run_id, TODAY = args.today
const VALIDATE = `python3 ${MOD}/src/map_validate.py --root ${ROOT}`
const CRIT = args.criteria_refs
  ? `Criteria: copy each company's per-set reference from ${args.criteria_refs} into "criteria" ({<set-id>@<version>: <ref>}) if it is there; otherwise "criteria": {}. Do not screen.`
  : 'Criteria: write "criteria": {} (no per-set reference was given). Do not screen.'
const RULES = `You are building one fork's knowledge map: domain maps, company profiles, company cards and theme scans. Read ${MOD}/README.md first: it is the schema and the grounding rules, and output that breaks them fails.
Ground rules that matter most:
- Every number carries an evidence id resolving to an evidence entry: url, a verbatim quote of at most 40 words containing the number, the document and page/section, loaded ${TODAY}. Load the page yourself; never quote from memory.
- Primary sources first: 10-K/10-Q/20-F/40-F and annual/interim reports, company investor pages, regulators. A market size from a research firm is "THIRD-PARTY EST (<publisher>, <year>)". Competitors from the company's own filing ("Competition" in 10-K Item 1, 20-F Item 4) where it names them.
- No invented shares, ranks or "leader" claims. Unknown is N/A·NOTFOUND with what you searched (a figure the company does not disclose is NOTFOUND too, saying so); only the gap codes of the README are used. Your own arithmetic is CALC with its inputs.
- No open questions anywhere ("TBD", "to check", "?"): type the gap.
- Relevance tiers exactly as the README defines them (core / partial / peripheral), each citing the evidence that sets it.
- Domain slugs: use the slugs of ${ROOT}/domains/*.md and the domain tasks in ${ROOT}/work_queue.json; propose a new slug (kebab-case, a real technology or market domain, not a sector label) in new_tasks only when none fits.
- ${CRIT}
- Never write a holding, a quantity, a value, a cost or an account fact into any file, and never put one into a request (a URL, a search, a form). A request may name a company; nothing else about anyone's book.
Tools and limits: SEC EDGAR needs the User-Agent "${UA}" (data.sec.gov/submissions/CIK##########.json lists filings; efts.sec.gov/LATEST/search-index?q=... is full-text search; pause about 0.2 s between SEC requests). A login page, a paywall or a bot check is N/A·PAYWALL with the URL tried: never work around it. If a source blocks you, try another primary copy (the investor-page PDF, the filing's other format) and otherwise type the N/A; never stall on one source. Never touch any path outside ${ROOT} and your scratch; never run git; never push; never create scheduled tasks or triggers; never use a browser. Keep to about 30 minutes of work.`

const RES = { type: 'object', properties: {
  files: { type: 'array', items: { type: 'string' } }, validator_passes: { type: 'boolean' }, evidence_count: { type: 'number' },
  summary: { type: 'string', description: '3-6 lines: what the output now says that matters most' },
  new_tasks: { type: 'array', items: { type: 'object', properties: {
    type: { type: 'string', enum: ['domain', 'company'] }, target: { type: 'string', description: 'domain slug or ticker' },
    name: { type: 'string' }, priority: { type: 'number' }, why: { type: 'string' } },
    required: ['type', 'target', 'name', 'priority', 'why'] } } },
  required: ['files', 'validator_passes', 'evidence_count', 'summary', 'new_tasks'] }
const ISS = { type: 'object', properties: {
  issues: { type: 'array', items: { type: 'object', properties: {
    severity: { type: 'string', enum: ['blocking', 'major', 'minor'] }, where: { type: 'string' }, problem: { type: 'string' },
    evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['severity', 'where', 'problem', 'evidence', 'fix'] } },
  checked: { type: 'array', items: { type: 'string' }, description: 'files or tickers you actually re-checked' },
  sources_reloaded: { type: 'number' }, sources_failed: { type: 'number' },
  missing: { type: 'array', items: { type: 'string' } }, verdict: { type: 'string', enum: ['clean', 'fixable', 'unsound'] } },
  required: ['issues', 'checked', 'sources_reloaded', 'sources_failed', 'missing', 'verdict'] }
const FIX = { type: 'object', properties: {
  verified: { type: 'boolean' }, verified_files: { type: 'array', items: { type: 'string' } }, validator_passes: { type: 'boolean' },
  applied: { type: 'number' }, rebutted: { type: 'number' }, remaining: { type: 'array', items: { type: 'string' } }, note: { type: 'string' } },
  required: ['verified', 'verified_files', 'validator_passes', 'applied', 'rebutted', 'remaining', 'note'] }

const listCos = t => !(t.seed && t.seed.companies) ? `(read this batch's company list, seed.companies of task ${t.id}, from ${ROOT}/work_queue.json)` : t.seed.companies.map(c => `${c.ticker} (${c.name}; ${c.exchange || ''}; CIK ${c.cik || ''}; ${c.industry || ''})`).join('\n  ')
const brief = t => {
  if (t.type === 'domain') return `TASK ${t.id}: write the DOMAIN map ${ROOT}/${t.output} for "${t.name}" (slug ${t.target}, parent ${(t.seed && t.seed.parent) || ''}). Seed tickers to start from (not a limit, not a guarantee they belong): ${((t.seed && t.seed.seed_tickers) || []).join(' ')}. Map the value chain stage by stage; place every player that matters (listed, foreign and private) with role, share or rank (cited), exposure, edge, latest move; say who is gaining or losing and why; list the news terms (products, standards, agencies, events) that move it, also as aliases in the front matter. Read existing files in ${ROOT}/domains, companies and cards that touch this domain and stay consistent (or correct them in your summary).`
  if (t.type === 'company') return `TASK ${t.id}: write the COMPANY profile ${ROOT}/${t.output} for ${t.target} (${t.name}; ${(t.seed && t.seed.why) || ''}). From its latest annual and interim filings: business mix with revenue %, every domain it belongs to with its tier and position against the competitors its own filing names, key numbers, what news moves it. If ${ROOT}/cards/${t.target.replace(' ', '_')}.json exists, start from it and stay consistent.`
  if (t.type === 'cards') return `TASK ${t.id}: write one CARD per company, as ${ROOT}/cards/<TICKER>.json (schema in the README, "Card schema"), for these companies (at most ${CAP}):\n  ${listCos(t)}\nFor each, from its latest 10-K (20-F or 40-F for a foreign filer; the annual report if it files neither): Item 1 business and competition, and the segment note. Fill what_it_does, segments with revenue and % for the latest fiscal year, every domain with tier and the evidence that sets it, competitors_named from its own filing, key_numbers (revenue, operating income or margin, revenue growth; latest FY), customer_concentration, criteria. Skip nothing silently: a company you cannot source gets a card whose fields are typed N/As with what you searched. Run ${VALIDATE} <each card> until each passes.`
  return `TASK ${t.id}: THEME SCAN of the input module ${(t.seed && t.seed.module) || ''} for ${t.target}, written to ${ROOT}/${t.output}. Read that module's own scan seed (${JSON.stringify(t.seed || {})}) and its identifier rule; list everything it published that period, cluster the items into technology themes a market could move on (at least 3 items each); for each cluster give its item count, at least 3 item ids, the existing domain slug it maps to (see ${ROOT}/work_queue.json and domains/) or a proposed new domain, and the listed companies that lead it, each with a source. Write the file with a json front-matter block {"type":"scan","module":"${(t.seed && t.seed.module) || ''}","period":"${t.target}","items_total":{...},"clusters":[{"name":..., "n":..., "domain" or "new_domain":..., "ids":[...], "leaders":[...]}],"as_of":"${TODAY}","run":"${RUN}"} and a readable table below it. Put new domains (priority 2 if the cluster has 10+ items, else 3) and leader companies without a file (priority 3) in new_tasks.`
}
const outName = t => t.type === 'cards' ? `the cards of ${t.id} in ${ROOT}/cards/ (its tickers: seed.tickers of ${t.id} in ${ROOT}/work_queue.json)` : `${ROOT}/${t.output}`

const research = t => agent(`${RULES}

${brief(t)}
Write with your Write tool and run ${VALIDATE} on what you wrote until it passes. Set "run": "${RUN}", "as_of": "${TODAY}", "verified": false. In new_tasks list companies and domains you found that deserve their own file (priority 2 for a core player of a priority-1 domain, else 3).`,
  { label: `research:${t.id}`, phase: 'Research', schema: RES, effort: t.type === 'cards' ? 'medium' : 'high' })

const verifyAsk = t => t.type === 'cards'
  ? `Re-check every card in full (every number's source re-loaded, the quote verbatim, tiers against the README, competitors against the company's own filing).`
  : t.type === 'scan'
  ? `Re-run the source module's count for the period and confirm items_total; open at least 2 ids per cluster and confirm they belong to it; confirm every leader claim has a source; name clusters the scan missed.`
  : `Re-load the URL behind EVERY number in the "Players and position" / "Position by domain", "Market", "Business mix" and "Key numbers" sections, and at least half of the rest; confirm each quote is verbatim and supports the exact claim, period and unit. Check every tier against the README's definition. Check competitor claims against the companies' own filings. Act as a completeness critic: which players that a domain expert would name are missing, and which listed ones do not belong?`

const verify = (r, t) => r && agent(`${RULES}

YOU ARE AN ADVERSARIAL VERIFIER of ${outName(t)} (task ${t.id}). Default to finding problems. ${verifyAsk(t)} Do not edit any file. Return every issue with the exact fix, and list what you actually checked.
The researcher's summary: ${JSON.stringify(r.summary)}`,
  { label: `verify:${t.id}`, phase: 'Verify', schema: ISS, effort: 'high' }).then(v => ({ r, v }))

const fix = (rv, t) => !rv ? null : !rv.v ? { ...rv, f: null } : agent(`${RULES}

YOU ARE THE FIXER for ${outName(t)} (task ${t.id}). Below are an adversarial verifier's issues. Apply each one, or rebut it with evidence you load now (record the rebuttal in the file's Gaps/Evidence, or the card's evidence). Add what the verifier says is missing if it meets the README's rules, with evidence. Re-run ${VALIDATE} on every file you touched until it passes. Set "verified": true on a file ONLY if the verifier actually re-checked it (its "checked" list) and every blocking and major issue on it is applied or rebutted with loaded evidence; leave the rest "verified": false. Return verified_files.
VERIFIER RESULT: ${JSON.stringify(rv.v)}`,
  { label: `fix:${t.id}`, phase: 'Fix', schema: FIX, effort: 'high' }).then(f => ({ ...rv, f }))

const results = await pipeline(args.tasks, research, verify, fix)
return args.tasks.map((t, i) => {
  const x = results[i]
  if (!x || !x.r) return { id: t.id, type: t.type, status: 'failed', why: 'research returned nothing' }
  const verified = !!(x.f && x.f.verified && x.f.validator_passes)
  return { id: t.id, type: t.type, files: x.r.files, status: verified ? 'verified' : (x.r.validator_passes ? 'done' : 'failed'),
           summary: x.r.summary, new_tasks: x.r.new_tasks, evidence_count: x.r.evidence_count,
           verifier: x.v ? { verdict: x.v.verdict, issues: x.v.issues.length, checked: x.v.checked, reloaded: x.v.sources_reloaded, failed: x.v.sources_failed, missing: x.v.missing } : null,
           fix: x.f || null }
})
