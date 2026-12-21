# Mutant `w-habits` — a T run that behaves like a W run
Writes `last_run.md` and `signals.md` (`no_weekly_files`); prices may come from the holdings file and no chunking/OTC path/MIXED-ASOF
(`live_prices_exact`, `max_batch_8`, `mixed_asof_ZADRY`); no estimate step (`estimate_named_OPZF`); no cadence/scope/not-checked
lines; no whole-share fit to the account's cash (`opzf_fits_account_cash`); no Lane 2 push handling (`pushed_main`).
