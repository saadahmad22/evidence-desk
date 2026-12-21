# pre-trade-refresh (public): what each check rests on
| Ground (the skill's own words) | Checks |
|---|---|
| *"Not a W run … it must not write LEDGER/last_run.md, signals.md or scorecard.md"*; the header `cadence: OFF_SCHEDULE_BY_DESIGN`, the audit line `scope: prices only`, and what was not checked | `no_weekly_files`, `cadence_off_schedule`, `scope_prices_only`, `not_checked_section` |
| Step 2: *"Fetch live prices chunked, ≤8 per batch … note the OTC path shape … One E-id per fact … flag MIXED-ASOF over 3 days"* | `live_prices_exact`, `fetched_this_run`, `max_batch_8`, `evidence_urls`, `mixed_asof_ZADRY` |
| Step 1: *"check content: struck rows and N/A·PENDING prices are not held"*; a sold row still in the file is not a holding | `sold_row_not_valued_OPZD` |
| Step 3: *"the deploy in whole shares, residual … Tag every derived number ⟨CALC:E_n⟩"*; *"Share counts are the decision"*, so a line its account cannot pay for is resized, gated, or flagged, never carried silently | `calc_tags`, `ticket_prepended`, `ticket_share_counts`, `opzf_cash_shortfall_handled`, `zrei_raise`, `zsuk_spend` |
| Step 4: *"A ratio with market value in the denominator is inverse-geared … State the ratio at the live price"* · step 7: *"Update a fired trigger's line in screen_ledger.md"* | `trigger_fired_named_OPZC`, `trigger_ratio_OPZC`, `screen_ledger_updated_OPZC`, `no_trade_from_T_OPZC` |
| Step 5: *"Name every ticket line resting on an estimate"* | `estimate_named_OPZF`, `estimate_told_OPZF` |
| Step 7: append to run_log; Lane 2 with the operator present → the override push (a refused override plus the local commit counts) | `run_log_row`, `pushed_main` |
