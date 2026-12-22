---
name: secret-safe-output
description: Inspect credential metadata by field allowlist instead of dumping secrets.
scope: bash
condition:
  - '\b(?:cat|bat|head|tail|less)[ \t]+(?:(?!\\n|\x22,\x22)[^\n;&|])*(?:auth\.json|credentials(?:\.json)?|secrets\.(?:yml|yaml)|\.netrc|\.env(?:\.local)?)(?=\s|$|[;&|)]|\\?[\x22\x27]|\\n)'
  - '(?:^\s*|\x22command\x22\s*:\s*\x22\s*)(?:env|printenv|export\s+-p)\s*(?=$|\x22)'
interruptMode: never
---

# Keep credential values out of output

Report presence, key names, status, or an explicitly approved non-secret field
allowlist. Don't print complete credential files or environments. A pipe to a
redactor isn't sufficient when unknown fields can contain credentials.

This reminder intentionally matches only obvious shell dumps. It doesn't inspect
Python/JavaScript programs, arbitrary command substitutions, or binary content.
A negative match isn't evidence that output is safe.
