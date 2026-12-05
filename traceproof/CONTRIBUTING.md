# Contributing

Help improve trace verification with reproducible fixtures, explicit invariants and clear limitations.

1. Start from a synthetic fixture in examples/.
2. State the expected invariant and result (including finding code and line).
3. Add a failing regression test before changing the verifier.
4. Run `python -m unittest discover -v`. For MCP changes, install the optional dependency and run its integration test.

Do not submit real customer logs, secret tokens, personal data or proprietary prompts. For suspected security issues, avoid public disclosure of exploitable details or sensitive evidence; contact the repository owner privately through an existing trusted channel.

The repository is public; a dedicated distribution license has not yet been selected. Confirm applicable permissions before redistribution.
