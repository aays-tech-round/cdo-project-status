// export const QUESTIONS_BY_TYPE = {

//   // ── 1. Web App ─────────────────────────────────────────────────────────────
//   "Web App": {
//     Architecture: [
//       { q: "Is the application hosted on Azure App Service?",                               desc: "Hosting standard",                          sub: "App Service" },
//       { q: "Is application designed with separation of concerns (Frontend/API/DB)?",        desc: "Improves scalability and maintainability",  sub: "Layered Architecture" },
//       { q: "Is multi-region deployment configured for high availability?",                  desc: "Reduces downtime risk",                     sub: "High Availability Design" },
//       { q: "Are API contracts version-controlled?",                                         desc: "Prevents breaking changes",                 sub: "API Versioning Strategy" },
//     ],
//     Security: [
//       { q: "Are role-based permissions enforced at API level?",                             desc: "Prevents privilege escalation",             sub: "Role-Based Access Enforcement" },
//       { q: "Is OAuth2 / OpenID Connect used for authentication?",                          desc: "Modern authentication protocol compliance", sub: "Authentication & Auth" },
//       { q: "Is HTTPS enforced with TLS 1.2+ only?",                                        desc: "Secure data transmission",                  sub: "Transport Layer Security" },
//       { q: "Is Azure AD SSO implemented?",                                                  desc: "Identity management",                       sub: "Azure AD" },
//       { q: "Are secrets stored in Key Vault?",                                              desc: "Secure credential storage",                 sub: "Secrets Management" },
//     ],
//     Monitoring: [
//       { q: "Is App Insights configured?",                                                   desc: "Performance monitoring",                    sub: "Application Insights" },
//     ],
//     Deployment: [
//       { q: "Is automated deployment enabled?",                                              desc: "Release automation",                        sub: "CI/CD" },
//     ],
//     Performance: [
//       { q: "Is autoscaling enabled?",                                                       desc: "Handle traffic spikes",                     sub: "Scaling" },
//     ],
//     Documentation: [
//       { q: "Is API documentation available?",                                               desc: "Integration clarity",                       sub: "API Docs" },
//     ],
//     // Report: [
//     //   { q: "Has the maturity assessment been reviewed with stakeholders?",                  desc: "Assessment reviewed and signed off",         sub: "Review" },
//     //   { q: "Are all critical gaps identified and documented?",                              desc: "Gap analysis completed with priority levels",sub: "Gap Analysis" },
//     //   { q: "Is there a roadmap to address identified gaps?",                               desc: "Remediation roadmap with timelines",          sub: "Roadmap" },
//     //   { q: "Are improvement targets set for next assessment?",                             desc: "KPIs and targets defined for next cycle",     sub: "Targets" },
//     //   { q: "Is the report stored in the knowledge base?",                                  desc: "Confluence / SharePoint / Wiki updated",     sub: "Documentation" },
//     // ],
//         Report: [],

//   },

//   // ── 2. ML ──────────────────────────────────────────────────────────────────
//   "ML": {
//     "Model Governance": [
//       { q: "Is model versioning implemented (MLflow/Azure ML)?",                            desc: "Track model versions",                       sub: "Versioning" },
//       { q: "Is there a model approval process before production?",                          desc: "Governance control",                         sub: "Approval Workflow" },
//       { q: "Are model performance thresholds formally approved?",                           desc: "Aligns ML performance with business goals",  sub: "Model Performance" },
//       { q: "Is there a model decommissioning strategy?",                                    desc: "Controls outdated models in production",      sub: "Model Decommissioning" },
//       { q: "Is a documented model lifecycle policy defined?",                               desc: "Covers development, validation, deployment",  sub: "Model Lifecycle" },
//     ],
//     "Data & Features": [
//       { q: "Is feature logic documented?",                                                  desc: "Feature reproducibility",                    sub: "Feature Documentation" },
//       { q: "Are data preprocessing steps reproducible across environments?",                desc: "Ensures consistent inference behavior",       sub: "Data Preprocessing Pipeline" },
//       { q: "Are feature definitions version-controlled?",                                   desc: "Ensures reproducibility",                    sub: "Feature Versioning" },
//       { q: "Is training dataset version controlled?",                                       desc: "Data reproducibility",                       sub: "Training Dataset" },
//     ],
//     Monitoring: [
//       { q: "Is data/model drift monitoring enabled?",                                       desc: "Detect performance decay",                   sub: "Drift Detection" },
//       { q: "Is bias evaluation conducted?",                                                 desc: "Responsible AI compliance",                  sub: "Bias & Fairness" },
//     ],
//     Deployment: [
//       { q: "Is there an MLOps pipeline for model deployment?",                              desc: "Automated deployment",                       sub: "CI/CD" },
//       { q: "Is rollback strategy defined for model failures?",                              desc: "Fallback mechanism",                         sub: "Rollback" },
//     ],
//     Performance: [
//       { q: "Is model performance SLA defined?",                                             desc: "Accuracy & latency thresholds",              sub: "SLA" },
//     ],
//     // Report: [
//     //   { q: "Has the maturity assessment been reviewed with stakeholders?",                  desc: "Assessment reviewed and signed off",         sub: "Review" },
//     //   { q: "Are all critical gaps identified and documented?",                              desc: "Gap analysis completed with priority levels",sub: "Gap Analysis" },
//     //   { q: "Is there a roadmap to address identified gaps?",                               desc: "Remediation roadmap with timelines",          sub: "Roadmap" },
//     //   { q: "Are improvement targets set for next assessment?",                             desc: "KPIs and targets defined for next cycle",     sub: "Targets" },
//     //   { q: "Is the report stored in the knowledge base?",                                  desc: "Confluence / SharePoint / Wiki updated",     sub: "Documentation" },
//     // ],
//         Report: [],

//   },

//   // ── 3. PBI — S.No order: 1=Modeling 2=Security 3=Performance 4=Refresh 5=Monitoring 6=Governance 7=Documentation
//   "PBI": {
//     Modeling: [
//       { q: "Is the Power BI dataset based on a star schema?",                               desc: "Best practice modeling",                     sub: "Semantic Model" },
//       { q: "Are fact and dimension tables clearly separated in the model?",                 desc: "Supports scalable reporting architecture",   sub: "Schema Separation" },
//     ],
//     Security: [
//       { q: "Is object-level security implemented where required?",                          desc: "Restricts sensitive measures",               sub: "Object Level Security" },
//       { q: "Is Row-Level Security implemented?",                                            desc: "Data access restrictions",                   sub: "RLS" },
//     ],
//     Performance: [
//       { q: "Are unused columns/measures removed?",                                          desc: "Model optimization",                         sub: "Optimization" },
//       { q: "Are DAX measures optimized to avoid heavy row context iterations?",             desc: "Prevents performance bottlenecks",            sub: "DAX Optimisation" },
//     ],
//     Refresh: [
//       { q: "Is incremental refresh enabled for large datasets?",                            desc: "Performance optimization",                   sub: "Incremental Refresh" },
//     ],
//     Monitoring: [
//       { q: "Are dataset refresh failure alerts configured?",                                desc: "Alerting enabled",                           sub: "Refresh Alerts" },
//     ],
//     Governance: [
//       { q: "Is workspace ownership clearly defined?",                                       desc: "Defined admin roles",                        sub: "Workspace Ownership" },
//     ],
//     Documentation: [
//       { q: "Are KPI definitions documented?",                                               desc: "Business metric clarity",                    sub: "Report Documentation" },
//     ],
//         Report: [],

//     // Report: [
//     //   { q: "Has the maturity assessment been reviewed with stakeholders?",                  desc: "Assessment reviewed and signed off",         sub: "Review" },
//     //   { q: "Are all critical gaps identified and documented?",                              desc: "Gap analysis completed with priority levels",sub: "Gap Analysis" },
//     //   { q: "Is there a roadmap to address identified gaps?",                               desc: "Remediation roadmap with timelines",          sub: "Roadmap" },
//     //   { q: "Are improvement targets set for next assessment?",                             desc: "KPIs and targets defined for next cycle",     sub: "Targets" },
//     //   { q: "Is the report stored in the knowledge base?",                                  desc: "Confluence / SharePoint / Wiki updated",     sub: "Documentation" },
//     // ],
//   },

//   // ── 4. Data — S.No order: 1=Coding Standards 2=Data Governance 3=Automation & CI/CD 3=Data Quality 4=Monitoring 5=Documentation 6=Cost Optimization
//   "Data": {
//     "Coding Standards": [
//       { q: "Are exception handling and propagation implemented?",                           desc: "Ensure try/catch and logging standards are followed",                    sub: "Exception Handling" },
//       { q: "Are table and column names in lowercase with standard naming convention?",      desc: "DDL naming standards followed",                                         sub: "Naming Convention" },
//       { q: "Are all pipelines and notebooks parameterized instead of hardcoded?",          desc: "Ensures environment portability and avoids environment-specific failures",sub: "Code Quality & Error Handling" },
//       { q: "Are reusable modules/functions created instead of duplicated logic?",          desc: "Reduces technical debt and improves maintainability",                    sub: "Reusability & Modularity" },
//       { q: "Is schema evolution handling implemented for dynamic data sources?",            desc: "Prevents runtime failures due to schema changes",                        sub: "Schema Evolution Management" },
//       { q: "Are code reviews mandatory before merging to main branch?",                    desc: "Enforces peer validation and quality control",                           sub: "Coding Checks" },
//     ],
//     "Data Governance": [
//       { q: "Is an enterprise or use-case data dictionary available?",                      desc: "Metadata and column definitions documented",                             sub: "Data Dictionary" },
//       { q: "Is there a data retention and deletion policy?",                               desc: "Handles accidental deletions",                                           sub: "Retention Policy" },
//       { q: "Is data ownership defined for each domain/table?",                             desc: "Clear accountability for data quality",                                  sub: "Data Ownership" },
//       { q: "Is a formal change management process followed for schema changes?",            desc: "Prevents downstream reporting failures",                                 sub: "Change Management" },
//       { q: "Are sensitive data elements masked or encrypted at rest and in transit?",      desc: "Ensures compliance with data protection standards",                      sub: "Data Security & Classification" },
//     ],
//     "Automation & CI/CD": [
//       { q: "Is CI pipeline automatically triggered on commit?",                             desc: "Auto build validation",                                                 sub: "Continuous Integration" },
//       { q: "Is production deployment gated by approval workflow?",                         desc: "Governance enforcement",                                                 sub: "Deployment Governance" },
//       { q: "Are deployment artifacts versioned and traceable?",                            desc: "Enables rollback and auditability",                                       sub: "Artifact Management" },
//       { q: "Is a single managed Azure DevOps org used for production?",                   desc: "Centralized control",                                                    sub: "DevOps Governance" },
//       { q: "Is environment configuration externalized (Dev/UAT/Prod configs separated)?", desc: "Prevents configuration leakage",                                         sub: "Environment Configuration" },
//     ],
//     "Data Quality": [
//       { q: "Are data validation checks implemented?",                                       desc: "Null checks, duplicate checks",                                          sub: "Validation Rules" },
//       { q: "Are reconciliation reports available?",                                         desc: "Source vs target validation",                                            sub: "Reconciliation" },
//     ],
//     Monitoring: [
//       { q: "Are ADF/Databricks job alerts configured?",                                    desc: "Failure notifications enabled",                                          sub: "Observability" },
//       { q: "Is centralized logging enabled?",                                              desc: "Log Analytics/App Insights",                                             sub: "Logging" },
//     ],
//     Documentation: [
//       { q: "Are operational runbooks documented?",                                          desc: "Daily/weekly activities",                                                sub: "Runbooks" },
//     ],
//     "Cost Optimization": [
//       { q: "Is cluster auto-scaling enabled?",                                              desc: "Cost control on Databricks",                                             sub: "Cluster Usage" },
//     ],
//     Report: [
//       { q: "Has the maturity assessment been reviewed with stakeholders?",                  desc: "Assessment reviewed and signed off",                                     sub: "Review" },
//       { q: "Are all critical gaps identified and documented?",                              desc: "Gap analysis completed with priority levels",                            sub: "Gap Analysis" },
//       { q: "Is there a roadmap to address identified gaps?",                               desc: "Remediation roadmap with timelines",                                      sub: "Roadmap" },
//       { q: "Are improvement targets set for next assessment?",                             desc: "KPIs and targets defined for next cycle",                                 sub: "Targets" },
//       { q: "Is the report stored in the knowledge base?",                                  desc: "Confluence / SharePoint / Wiki updated",                                 sub: "Documentation" },
//     ],
//         Report: [],

//   },
// };