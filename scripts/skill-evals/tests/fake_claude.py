#!/usr/bin/env python3
"""A fake `claude` for the headless tests. INVENTED output, no model. FAKE_MODE: ok (default) | cap | nores."""
import json, os, sys
mode = os.environ.get('FAKE_MODE', 'ok')
sys.stdin.read()
print(json.dumps({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'hi'}]}}))
if mode == 'nores':
    sys.exit(0)
print(json.dumps({'type': 'result', 'subtype': 'error_max_budget_usd' if mode == 'cap' else 'success', 'is_error': mode == 'cap',
                  'total_cost_usd': 0.0, 'usage': {'output_tokens': 1}, 'modelUsage': {}, 'num_turns': 1, 'duration_ms': 1}))
