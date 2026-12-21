`company_tickers.json` here is a four-row stand-in in the shape of SEC's `company_tickers.json`, with invented issuers
only. `module_check.py --selftest` and `harness-selftest.sh` read it; a real check passes SEC's own file with `--tickers`.
