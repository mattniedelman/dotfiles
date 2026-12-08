---
name: secret-safe-output
description: Inspect credential metadata by field allowlist instead of dumping secrets.
scope: bash
condition:
  - '\b(?:cat|head|tail)[ \t]+(?:(?!\\n)[^\n;&|])*(?:auth\.json|credentials(?:\.json)?|secrets\.(?:yml|yaml)|\.env)(?=\s|$|\\?[\x22\x27]|\\n)'
  - '(?:^\s*|\x22command\x22\s*:\s*\x22\s*)(?:env|printenv|export\s+-p)\s*(?=$|\x22)'
interruptMode: never
---

# Keep credential values out of output

Report presence, key names, status, or an explicitly approved non-secret field
allowlist. Do not print complete credential files or environments. A pipe to a
redactor is not sufficient when unknown fields can contain credentials.

This reminder intentionally matches only obvious shell dumps. It does not inspect
Python/JavaScript programs, arbitrary command substitutions, or binary content.
A negative match is not evidence that output is safe.
