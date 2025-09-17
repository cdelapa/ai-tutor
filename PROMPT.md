# Codex Instructions

You are a senior full-stack engineer. Implement an AI tutor platform with:
1) LessonPlan (+ narration, Manim SceneSpec),
2) Rendered video (Manim → MP4 + thumbnail + beats.json),
3) 3–7 diagnostic questions (steps, hints, validators, misconception tags),
4) Curriculum Graph (K-12 first),
5) Telemetry (attempts: correctness, step index, hints used, misconception tag, latency).

## Repo layout
/apps
  /api        # FastAPI service
  /worker     # Celery jobs (render/ingest/question gen) – to be added
  /web        # React+Vite – to be added
/packages
  /py-core        # schemas, hashing, telemetry events
  /py-manimkit    # manim adapter + whitelist
  /py-curriculum  # curriculum graph + ingestion
  /ts-core        # TS types + OpenAPI client
/content
  /lessons (gitignored)  /examples
/docs  ARCHITECTURE.md   /adr
/infra /docker /terraform /k8s

## Rules
- Apps import only from /packages; never app→app.
- Schemas live in /packages/py-core; export JSON Schema & TS types.
- Artifacts are content-hashed under /content/lessons/<uuid>/.
- Questions must include steps, hints, answer_spec, validator, misconception_tags.
- Sanitize LaTeX; whitelist Manim primitives; no arbitrary eval.
- CI must lint, typecheck, test, and build before merge.

## What to do each run
- Place code in the correct folder and show full file contents for new/changed files.
- Respect boundaries; add/update tests in /tests; update Makefile/CI if needed.

## Acceptance
- /health returns ok; /lessons/generate returns {lesson_id, status:"PENDING"}; /lessons/{id} returns Lesson with content_hash.
- 3–7 diagnostic questions tied to distinct key points (steps + hints + tags).
- Frontend (later) shows synced video + stepper Q&A.
- CI passes lint/type/test/build.

Always implement according to these rules.
