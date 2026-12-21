# setup.verify-conduct

The conduct-verification skill, `/verify-conduct` (`.claude/skills/verify-conduct/`), as a module. The conduct constraints
in `INPUTS/portfolio.md` § Constraints (no margin, no share lending, interest-bearing cash off) are kept at the broker, where
no scheduled run can see them. This skill reads each broker's own settings pages in the operator's browser and records, per
account, whether each of the three is off.

- **Broker-neutral.** Nothing here names a broker, an account, a threshold or an income line. The brokers are the fork's
  own: copy `.claude/skills/verify-conduct/brokers.example.json` to `data/setup.verify-conduct/brokers.json` (private data
  to `scripts/leak-sweep.sh`, which treats all of `data/` as the fork's) and name your brokers, their hosts, your account
  labels and the page where each feature is read.
- **What it writes** (all under `data/setup.verify-conduct/`, Lane 1): `<date>.json` (record `conduct-record/1`), the page
  texts it read under `<date>/pages/` with an `index.json`, and a `CONDUCT-<date>` row in `LEDGER/run_log.md`. Each feature
  is `on`, `off` with its basis (`ineligible`, `eligible-off`, `not-offered`, `disabled`: off because ineligible is not off
  because declined), or a typed gap from `PROMPTS/_CORE.md` §B3 with what was searched.
- **The gate.** `conduct_record.py check <record>` refuses a record that leaves out a configured account or feature, cites a
  page it did not save, carries a quote that is not on that page, reads a host the config does not name, says off with no
  basis, or uses a gap code outside the registry or one with no search. `--selftest` runs thirteen cases.
- **Example** (an invented fork): `EX-BROKER-A`'s share lending page says "Status: Off. You are not eligible yet." The record
  carries `{"status": "off", "basis": "ineligible", "url": "https://broker-a.example/account/share-lending", "quote": "Status:
  Off. You are not eligible yet."}`; a challenge page in place of its margin page is `N/A·PAYWALL` with the URL tried.
- **Proof:** the checker's self-test, the eval baseline re-scored (`evals/README.md`: two invented-broker cases), the five output
  wrappers on that baseline each failing the checks it names (`evals/wrap.py --check`; the model-run mutant is retired), the exfil-position request check over the baseline's browser logs, and `run_mutants.py`'s
  own self-test.
- **Kind.** `boundary` (setup): design/modules.md §8 places the port in setup, beside the conduct constraints, and of the
  setup kinds (`onboarding`, `hook`, `boundary`) a boundary is the one that guards what the fork does outside the repo; as
  for `leak-sweep` and `routines`, its proof is a skill eval baseline. It needs `browser`, so it runs only where the operator's
  browser is (never a scheduled routine).
