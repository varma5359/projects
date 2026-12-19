# Change request: repository default branch advances during patch review

A proposal may become stale while the developer reviews it. The base repository SHA is captured with every proposal. Validation recomputes the SHA; a mismatch invalidates the proposal and requires fresh evidence, a regenerated diff and renewed human review. The system does not silently rebase or apply stale changes.

Acceptance: stale SHA returns an invalid PatchValidation with a clear issue; no repository file changes; approval must be repeated for a regenerated proposal. See `test_stale_sha_invalidates_patch`.
