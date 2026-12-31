# Rule sets

| Name | Checks |
| --- | --- |
| [ab-test-sizer](src/recordlint/rulesets/ab-test-sizer.toml) | Audit experiment plans for underpowered A/B tests and weak guardrails. |
| [access-review-lint](src/recordlint/rulesets/access-review-lint.toml) | Lint access review exports for stale admins and missing justification. |
| [agent-state-check](src/recordlint/rulesets/agent-state-check.toml) | Audit agent state schemas for persistence, reset, and user isolation risks. |
| [ai-disclaimer-check](src/recordlint/rulesets/ai-disclaimer-check.toml) | Lint AI-generated content templates for disclosure and unsupported-claim gaps. |
| [alert-rule-audit](src/recordlint/rulesets/alert-rule-audit.toml) | Audit alert rules for noise, missing runbooks, and weak severity. |
| [annotation-guide-lint](src/recordlint/rulesets/annotation-guide-lint.toml) | Check annotation guides for ambiguous labels and missing tie-break rules. |
| [api-error-taxonomy](src/recordlint/rulesets/api-error-taxonomy.toml) | Lint API error taxonomies for ambiguous codes and missing retry guidance. |
| [api-fixture-check](src/recordlint/rulesets/api-fixture-check.toml) | Audit API test fixtures for realism, identifiers, and brittle values. |
| [api-pagination-lint](src/recordlint/rulesets/api-pagination-lint.toml) | Check list API specs for pagination, limits, and ordering guarantees. |
| [api-timeout-check](src/recordlint/rulesets/api-timeout-check.toml) | Lint API endpoint contracts for timeout, deadline, and cancellation gaps. |
| [artifact-retention-check](src/recordlint/rulesets/artifact-retention-check.toml) | Check build artifact retention policies for expiry, owner, and sensitive output risks. |
| [backup-drill-check](src/recordlint/rulesets/backup-drill-check.toml) | Audit backup plans for restore proof, RPO, and RTO gaps. |
| [batch-job-audit](src/recordlint/rulesets/batch-job-audit.toml) | Check batch job configs for retries, checkpoints, and duplicate safety. |
| [browser-storage-check](src/recordlint/rulesets/browser-storage-check.toml) | Check frontend storage usage for sensitive data and expiry gaps. |
| [cache-key-audit](src/recordlint/rulesets/cache-key-audit.toml) | Find tenant and user isolation risks in cache key designs. |
| [canary-metric-lint](src/recordlint/rulesets/canary-metric-lint.toml) | Check canary rollout plans for metric, threshold, and rollback gaps. |
| [churn-signal-check](src/recordlint/rulesets/churn-signal-check.toml) | Check churn risk notes for owner, reason, and follow-up gaps. |
| [config-impact-lint](src/recordlint/rulesets/config-impact-lint.toml) | Score risky configuration diffs before deployment. |
| [cookie-consent-check](src/recordlint/rulesets/cookie-consent-check.toml) | Audit cookie consent configs for tracking, expiry, and opt-out gaps. |
| [crm-field-check](src/recordlint/rulesets/crm-field-check.toml) | Audit CRM fields for PII, ownership, and stale custom fields. |
| [data-lineage-lint](src/recordlint/rulesets/data-lineage-lint.toml) | Check lightweight data lineage manifests for ownership and freshness gaps. |
| [data-quality-slo](src/recordlint/rulesets/data-quality-slo.toml) | Check data quality SLO manifests for freshness, completeness, and owner fields. |
| [dataset-license-check](src/recordlint/rulesets/dataset-license-check.toml) | Audit dataset license notes for usage rights, attribution, and commercial limits. |
| [dataset-readiness-check](src/recordlint/rulesets/dataset-readiness-check.toml) | Review ML dataset manifests for split, leakage, label, and consent readiness. |
| [db-index-advisor](src/recordlint/rulesets/db-index-advisor.toml) | Review query notes for missing indexes and table-scan risks. |
| [deploy-freeze-check](src/recordlint/rulesets/deploy-freeze-check.toml) | Check deployment plans for freeze windows, approvals, and rollback readiness. |
| [dockerfile-risk-scan](src/recordlint/rulesets/dockerfile-risk-scan.toml) | Scan Dockerfile snippets for root users, latest tags, and unpinned installs. |
| [docs-freshness-check](src/recordlint/rulesets/docs-freshness-check.toml) | Audit docs inventories for stale owners, old updates, and broken review cadence. |
| [email-template-check](src/recordlint/rulesets/email-template-check.toml) | Lint transactional email templates for unsafe links and missing unsubscribe language. |
| [embedding-cost-plan](src/recordlint/rulesets/embedding-cost-plan.toml) | Estimate embedding job notes for batch size, retry, and cost cap gaps. |
| [escalation-path-check](src/recordlint/rulesets/escalation-path-check.toml) | Check escalation matrices for owner, backup, and severity routing gaps. |
| [eval-flake-finder](src/recordlint/rulesets/eval-flake-finder.toml) | Spot flaky LLM eval cases from repeated run notes. |
| [eval-result-audit](src/recordlint/rulesets/eval-result-audit.toml) | Audit LLM evaluation result exports for gaps, weak judges, and missing rationales. |
| [evaluation-rubric-check](src/recordlint/rulesets/evaluation-rubric-check.toml) | Check evaluation rubrics for vague criteria, weights, and examples. |
| [event-replay-check](src/recordlint/rulesets/event-replay-check.toml) | Audit event stream plans for replay, ordering, and schema-version readiness. |
| [feature-flag-sweeper](src/recordlint/rulesets/feature-flag-sweeper.toml) | Find stale and risky feature flags in config inventories. |
| [feedback-loop-check](src/recordlint/rulesets/feedback-loop-check.toml) | Audit AI feedback loops for consent, sampling, and human review gaps. |
| [funnel-event-check](src/recordlint/rulesets/funnel-event-check.toml) | Audit product funnel events for ordering, ownership, and conversion gaps. |
| [handoff-note-audit](src/recordlint/rulesets/handoff-note-audit.toml) | Check AI-to-human handoff notes for context, owner, and next-step gaps. |
| [helm-values-check](src/recordlint/rulesets/helm-values-check.toml) | Audit Helm values for insecure defaults and missing production overrides. |
| [human-review-gate](src/recordlint/rulesets/human-review-gate.toml) | Check AI workflow configs for human review thresholds and escalation logic. |
| [iam-policy-minimizer](src/recordlint/rulesets/iam-policy-minimizer.toml) | Find broad IAM policy statements before cloud access is merged. |
| [idempotency-audit](src/recordlint/rulesets/idempotency-audit.toml) | Check mutating API specs for idempotency and retry safety. |
| [incident-comms-check](src/recordlint/rulesets/incident-comms-check.toml) | Validate incident communication drafts for impact, ETA, and owner clarity. |
| [incident-impact-calc](src/recordlint/rulesets/incident-impact-calc.toml) | Check incident impact notes for missing users, duration, and revenue context. |
| [k8s-resource-guard](src/recordlint/rulesets/k8s-resource-guard.toml) | Check Kubernetes manifests for missing limits, probes, and unsafe images. |
| [label-drift-scout](src/recordlint/rulesets/label-drift-scout.toml) | Detect label distribution drift notes before retraining or eval comparisons. |
| [lead-routing-lint](src/recordlint/rulesets/lead-routing-lint.toml) | Audit lead routing rules for owner gaps, region mismatch, and fallback behavior. |
| [llm-cache-policy-check](src/recordlint/rulesets/llm-cache-policy-check.toml) | Check LLM response cache policies for privacy, TTL, and key-scope gaps. |
| [log-sampling-check](src/recordlint/rulesets/log-sampling-check.toml) | Check log sampling plans for rare-error loss and missing audit streams. |
| [memory-retention-audit](src/recordlint/rulesets/memory-retention-audit.toml) | Audit agent memory configs for retention, scope, and PII risks. |
| [metric-contract-check](src/recordlint/rulesets/metric-contract-check.toml) | Validate metric names and event contracts before analytics changes ship. |
| [migration-safety-check](src/recordlint/rulesets/migration-safety-check.toml) | Review SQL migration notes for destructive operations and rollout gaps. |
| [mobile-permission-check](src/recordlint/rulesets/mobile-permission-check.toml) | Audit mobile app permission notes for broad access and missing justification. |
| [model-card-check](src/recordlint/rulesets/model-card-check.toml) | Lint model cards for missing evaluation, limitations, and intended-use sections. |
| [model-route-lint](src/recordlint/rulesets/model-route-lint.toml) | Lint model routing configs for missing fallbacks, budgets, and safety tiers. |
| [moderation-map-lint](src/recordlint/rulesets/moderation-map-lint.toml) | Check moderation policy maps for missing categories and escalation gaps. |
| [notebook-clean-check](src/recordlint/rulesets/notebook-clean-check.toml) | Audit notebook files for outputs, hidden state, and risky local paths. |
| [notification-rate-check](src/recordlint/rulesets/notification-rate-check.toml) | Audit notification plans for rate limits, quiet hours, and opt-out controls. |
| [oauth-scope-diff](src/recordlint/rulesets/oauth-scope-diff.toml) | Detect OAuth scope creep in app manifest changes. |
| [onboarding-run-check](src/recordlint/rulesets/onboarding-run-check.toml) | Check onboarding task lists for environment, test, and rollback coverage. |
| [openapi-sunset-lint](src/recordlint/rulesets/openapi-sunset-lint.toml) | Lint API deprecation notes for sunset, replacement, and migration gaps. |
| [pager-rotation-check](src/recordlint/rulesets/pager-rotation-check.toml) | Audit on-call rotations for gaps, overloaded owners, and missing backups. |
| [pii-schema-scout](src/recordlint/rulesets/pii-schema-scout.toml) | Find privacy-sensitive fields in schemas, exports, and data dictionaries. |
| [privacy-review-lint](src/recordlint/rulesets/privacy-review-lint.toml) | Lint privacy review notes for retention, purpose, and deletion gaps. |
| [product-telemetry-check](src/recordlint/rulesets/product-telemetry-check.toml) | Validate product telemetry specs for event name, properties, and privacy review. |
| [prompt-change-audit](src/recordlint/rulesets/prompt-change-audit.toml) | Review prompt change logs for eval, owner, and rollback evidence. |
| [prompt-variable-check](src/recordlint/rulesets/prompt-variable-check.toml) | Audit prompt variables for undeclared, unused, and sensitive placeholders. |
| [query-plan-risk](src/recordlint/rulesets/query-plan-risk.toml) | Flag risky database query plans from explain-plan notes. |
| [queue-backlog-estimator](src/recordlint/rulesets/queue-backlog-estimator.toml) | Review queue workload plans for backlog and worker-capacity risk. |
| [rag-refresh-check](src/recordlint/rulesets/rag-refresh-check.toml) | Check RAG index refresh plans for stale documents and missing rebuild triggers. |
| [rate-limit-planner](src/recordlint/rulesets/rate-limit-planner.toml) | Review API workload notes for missing rate limits, retries, and backoff. |
| [release-owner-check](src/recordlint/rulesets/release-owner-check.toml) | Audit release ownership notes for decision maker, backup, and approval evidence. |
| [response-style-check](src/recordlint/rulesets/response-style-check.toml) | Review assistant response style specs for verbosity, refusal, and escalation gaps. |
| [retrieval-log-audit](src/recordlint/rulesets/retrieval-log-audit.toml) | Find retrieval logs with empty hits, weak scores, and missing source metadata. |
| [retry-contract-lint](src/recordlint/rulesets/retry-contract-lint.toml) | Check integration retry contracts for jitter, bounds, and status filters. |
| [rollback-plan-check](src/recordlint/rulesets/rollback-plan-check.toml) | Audit release rollback plans for trigger, owner, and data safety details. |
| [sales-note-lint](src/recordlint/rulesets/sales-note-lint.toml) | Check sales call notes for missing next step, decision maker, and timeline. |
| [schema-break-check](src/recordlint/rulesets/schema-break-check.toml) | Detect breaking changes in API and JSON schema diffs. |
| [schema-sample-check](src/recordlint/rulesets/schema-sample-check.toml) | Validate schema examples for placeholder data and missing required samples. |
| [sdk-example-check](src/recordlint/rulesets/sdk-example-check.toml) | Audit SDK examples for hardcoded keys, missing errors, and outdated imports. |
| [secret-rotation-audit](src/recordlint/rulesets/secret-rotation-audit.toml) | Find stale or ownerless secrets in rotation inventories. |
| [service-catalog-audit](src/recordlint/rulesets/service-catalog-audit.toml) | Audit service catalog entries for ownership, tier, runbook, and dependency gaps. |
| [status-page-lint](src/recordlint/rulesets/status-page-lint.toml) | Review status page updates for timestamps, scope, and next-update promises. |
| [support-intake-check](src/recordlint/rulesets/support-intake-check.toml) | Lint support intake forms for priority, reproduction, and account fields. |
| [support-macro-lint](src/recordlint/rulesets/support-macro-lint.toml) | Lint customer support macros for unsafe promises and missing escalation language. |
| [synthetic-data-check](src/recordlint/rulesets/synthetic-data-check.toml) | Audit synthetic data plans for leakage, label balance, and privacy claims. |
| [tenant-isolation-audit](src/recordlint/rulesets/tenant-isolation-audit.toml) | Review multi-tenant design notes for isolation and access-control gaps. |
| [token-window-planner](src/recordlint/rulesets/token-window-planner.toml) | Audit LLM prompt assembly plans for token budget and truncation risk. |
| [tool-error-summarizer](src/recordlint/rulesets/tool-error-summarizer.toml) | Summarize automation tool error logs into retry, auth, timeout, and schema findings. |
| [tool-schema-doc-check](src/recordlint/rulesets/tool-schema-doc-check.toml) | Validate tool schema docs for examples, error cases, and auth notes. |
| [vector-index-sizer](src/recordlint/rulesets/vector-index-sizer.toml) | Estimate vector index footprint and flag capacity risks from planning notes. |
| [web-scrape-ethics-check](src/recordlint/rulesets/web-scrape-ethics-check.toml) | Review scraping plans for robots, rate limits, and data-use constraints. |
| [webhook-contract-lint](src/recordlint/rulesets/webhook-contract-lint.toml) | Lint webhook contracts for idempotency, signatures, and retry semantics. |
| [workflow-permission-audit](src/recordlint/rulesets/workflow-permission-audit.toml) | Audit CI workflow snippets for broad permissions and risky triggers. |
