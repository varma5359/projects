# AIE-MP-02 — Computer Vision Manufacturing Quality Inspection

## AIE-MP-02 — Computer Vision Manufacturing Quality Inspection

**Business problem:** Classify product images and flag visible defects in a simulated manufacturing inspection workflow.

**Build and submit:** Image dataset, augmentation, transfer learning, evaluation, confusion analysis and inference API. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show per-class metrics and false-negative analysis; document dataset licensing. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
aie-mp-02/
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

## Implementation blueprint — visual inspection under class imbalance

Define image capture conditions, defect taxonomy, acceptable/reject decision and inspection unit. Create a versioned dataset with image-level labels and source/lot/camera metadata. Split by production lot or capture session to reduce near-duplicate leakage. Compare a simple image baseline with transfer learning; apply augmentation only to training data. Evaluate per-class precision/recall, macro-F1, confusion matrix, false-negative rate for critical defects and calibration. If localization is required, distinguish classification from detection/segmentation and select the correct task.

Implement validate_image_manifest, load_and_transform_image, create_grouped_splits, train_vision_baseline, fine_tune_vision_model, evaluate_defect_classes, calibrate_inspection_threshold and predict_inspection_result.

Test lighting changes, blur, rotation, camera shift, unseen defect types, empty/corrupt images, class imbalance and out-of-distribution inputs. Include an uncertain/unknown route instead of forcing every image into pass/fail. Measure CPU/GPU inference latency and memory.

Evidence: dataset card, class distribution, split rationale, training configuration, per-class results, false-negative review, robustness tests and inference demo.


Define image capture conditions, defect taxonomy, acceptable/reject decision and inspection unit. Create a versioned dataset with image-level labels and source/lot/camera metadata. Split by production lot or capture session to reduce near-duplicate leakage. Compare a simple image baseline with transfer learning; apply augmentation only to training data. Evaluate per-class precision/recall, macro-F1, confusion matrix, false-negative rate for critical defects and calibration. If localization is required, distinguish classification from detection/segmentation and select the correct task.

Implement validate_image_manifest, load_and_transform_image, create_grouped_splits, train_vision_baseline, fine_tune_vision_model, evaluate_defect_classes, calibrate_inspection_threshold and predict_inspection_result.

Test lighting changes, blur, rotation, camera shift, unseen defect types, empty/corrupt images, class imbalance and out-of-distribution inputs. Include uncertain/unknown routing instead of forcing every image into pass/fail. Measure CPU/GPU inference latency and memory.

Evidence: dataset card, class distribution, split rationale, training configuration, per-class results, false-negative review, robustness tests and inference demo.

## Experience pathway (0–3 years)

### 0–1 years — core visual inspection
Prepare the documented image dataset and labels, inspect class balance, create a reproducible train/validation/test split, train the specified baseline and report the required classification/inspection metrics. Display representative correct and incorrect predictions; do not present model output as a certified quality decision.

### 1–2 years — reliable model evaluation
Complete the required image pipeline, augmentation/preprocessing, training, evaluation and inference path. Analyse per-class precision/recall, confusion matrix and false-negative cases; test image format, resolution and corrupt-file handling. Keep test data separate from model selection.

### 2–3 years — production-minded inspection quality
Within the same inspection scope, strengthen inference latency, batch processing, model/data version traceability, drift/error monitoring, access controls and human escalation for uncertain or safety-critical cases. Document limits and the cost of false acceptance versus false rejection.

**Technology tiers:** Core = the stated framework, vision model approach and required data tools. Supporting = the listed experiment, evaluation and inference tools. Optional stretch = optional acceleration/deployment components already named in the brief; not required for baseline completion.