# Distribution and hosting

Version 0.2.0 is a local package installed from this source tree. Build a wheel and source archive with a trusted Python build environment:

```bash
python -m pip install build
python -m build
python -m pip install dist/traceproof_agent_audit-0.2.0-py3-none-any.whl
traceproof --help
traceproof-playground --help
```

Verify the contents of the archives, run unit tests and smoke-test the installed package. The local CLI has no third-party runtime dependencies; the MCP and LangGraph extras are optional.

To host the static landing page, publish the contents of website/ through a static hosting provider. For GitHub Pages, choose the GitHub Actions publishing source in the repository's Pages settings, then manually run the prepared Deploy TraceProof website workflow. The workflow uploads only website/, not the source tree or traces. Confirm that the repository does not already host another Pages site before using this workflow. It includes only recorded examples and does not accept or transmit audit traces. The live playground is a separate loopback-only Python server.

Public distribution has not occurred. Before uploading artifacts to a registry, confirm distribution name availability, select an appropriate license with the repository owner, verify dependency constraints, review third-party notices and configure an authorized release identity. No registry credentials belong in source control.
