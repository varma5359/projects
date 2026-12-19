# Discovery and engagement record

**Simulated client:** BlueOak Software Engineering.  
**Stakeholders:** engineering lead, repository maintainer, developer and security reviewer.

## Discovery questions
- Which repositories and directories may be inspected?
- Which languages and dependency manifests matter?
- Which test runner and targets are trusted?
- Which roles may inspect code or request test execution?
- What evidence is required before applying a proposed change?

## Assumptions and scope
The demo inspects one local checkout and synthetic/public portfolio code. Repository navigation, explanations, dependency inspection, test discovery, allowlisted pytest execution and diff proposals are in scope. Hosted multi-tenant indexing, IDE integration, code writes, Git push, deployment and real identity-provider integration are out of scope.

## Acceptance requirements
Reject traversal and secret-file reads; bind evidence/proposals to a repository SHA; expose typed MCP tools; bound model/tool execution; include 40 evaluation tasks; require a separate human review decision; never apply or push automatically.
