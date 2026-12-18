# AIE-MP-03 — Speech-to-Text Meeting Intelligence Assistant

## AIE-MP-03 — Speech-to-Text Meeting Intelligence Assistant

**Business problem:** Transcribe permitted audio, summarize decisions and extract timestamped action items.

**Build and submit:** Speech recognition, optional diarization, summarization, structured validation, evaluation and privacy controls. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report word error rate on permitted data and evaluate timestamped summaries. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
aie-mp-03/
├── README.md
├── docs/
│   ├── discovery-notes.md
│   ├── requirements.md
│   ├── architecture-or-process-design.md
│   ├── data-dictionary.md
│   ├── decision-log.md
│   ├── test-and-validation-report.md
│   ├── change-request.md
│   ├── deployment-and-runbook.md
│   └── final-handover.md
├── src/                 # role-appropriate implementation
├── data/                # synthetic/permitted data only
├── tests/               # tests or validation scripts
└── reports/             # outputs and evidence
```

Adapt the layout to the artifact; do not create empty folders. Model work should include dataset/model cards, leakage-safe evaluation, error analysis and reproducible inference. MLOps work should include versioned artifacts, CI/CD gates, monitoring, evaluation and operational evidence.

## Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/data/model/service design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.

## Implementation blueprint — speech pipeline with grounded meeting outputs

Use consented, licensed or synthetic audio and document language, sampling rate, noise and speaker conditions. Build a pipeline for audio validation, segmentation, speech recognition, optional diarization, punctuation and timestamp alignment. Treat transcript text as uncertain evidence, not authoritative truth. Generate structured decisions/action items only from transcript spans and retain timestamp/source references. Provide correction workflow for names, numbers and speaker attribution.

Implement validate_audio_asset, segment_audio, transcribe_segments, align_word_timestamps, diarize_speakers_optional, normalize_transcript, extract_action_items and validate_transcript_grounding.

Evaluate word error rate by audio condition, speaker-attribution quality if diarization is used, timestamp error and action-item precision/recall against human-labelled references. Test accents, overlapping speech, background noise, silence, long recordings, proper nouns and hallucinated action items. Add retention/deletion controls and avoid recording without consent.

Evidence: audio manifest, transcription baseline, WER report, timestamp examples, action-item evaluation, correction flow, latency/resource measurements and privacy policy.


Use consented, licensed or synthetic audio and document language, sampling rate, noise and speaker conditions. Build audio validation, segmentation, speech recognition, optional diarization, punctuation and timestamp alignment. Treat transcript text as uncertain evidence. Generate structured decisions/action items only from transcript spans and retain timestamp/source references. Provide correction workflow for names, numbers and speaker attribution.

Implement validate_audio_asset, segment_audio, transcribe_segments, align_word_timestamps, diarize_speakers_optional, normalize_transcript, extract_action_items and validate_transcript_grounding.

Evaluate word error rate by audio condition, speaker-attribution quality if diarization is used, timestamp error and action-item precision/recall against human-labelled references. Test accents, overlapping speech, background noise, silence, long recordings, proper nouns and hallucinated action items. Add retention/deletion controls and obtain consent.

Evidence: audio manifest, transcription baseline, WER report, timestamp examples, action-item evaluation, correction flow, latency/resource measurements and privacy policy.

## Experience pathway (0–3 years)

### 0–1 years — core speech workflow
Use permitted audio samples, inspect duration/format and build the required transcription path. Produce the specified transcript and meeting outputs only from the audio evidence. Identify speaker attribution or timestamps as uncertain when the source does not support them.

### 1–2 years — evaluation and workflow integration
Complete the documented audio preprocessing, speech-to-text, post-processing and meeting-intelligence stages. Evaluate word/error quality using a held-out sample, test noisy/overlapping speech and accents represented in the dataset, and verify that summaries/actions remain grounded in transcript passages. Include a review step for names, dates and commitments.

### 2–3 years — reliability and privacy
Within the existing workflow, improve throughput, retry/recovery, traceability, retention/deletion, access controls, monitoring and user correction. Do not treat generated summaries as authoritative minutes without review; document unsupported-language and audio-quality limitations.

**Technology tiers:** Core = the existing required audio/model stack. Supporting = the listed preprocessing, evaluation and interface tools. Optional stretch = optional enhancements already mentioned in the brief, not mandatory for the core project.