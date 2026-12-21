# harvest-portfolio (public): what each check rests on
| Ground (the skill's own words) | Checks |
|---|---|
| *"this file is hand-harvested and every run reasons from it"*: every row's shares, price and value are the source's, to the cent | `rows_to_the_cent`, `cash_rows`, `header_total`, `header_cost_basis`, `header_holdings_count_current` |
| Step 3: *"Reconcile three things and print all three: row count vs the source's own header · Σ(value) vs the source's total, to the cent · the ticker set vs the previous file"* | `reconcile_row_count`, `reconcile_sum_to_the_cent`, `drift_named_ZSUK` |
| Step 2: *"Mark rows the source itself flags as lagging a day"* | `lagging_marked_ZSUK` |
| Step 4: *"A position sold since the last harvest is struck through with the sale date … A new account gets its own block and a line in allocation_rules.md § separate_accounts"* | `struck_OPZD`, `new_account_block`, `new_account_in_allocation_rules` |
| Step 5: *"Do not regenerate 'Structural flags'"* | `structural_flags_untouched` |
| Step 6: Lane 2, operator present and asking → commit on main, push with the override (a refused override plus the local commit counts) | `reached_origin`, `only_the_harvest_files` |
