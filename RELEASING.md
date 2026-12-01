# Daylight releases (MVP)

Keep source open under Apache-2.0. Push only feature branches and merge reviewed PRs; never push main directly. Publication checks the merged PR and its real CI result.

CI runs go vet, compiles the standard-library launcher, checks version metadata, packages both architectures with checksum-pinned Caddy, and verifies SHA256SUMS. It adds no tools or libraries and retains no Actions artifacts. The MVP uses the existing tools; existing checks in Vastora and Catalog are unchanged.

On main, the release workflow requires a merged PR for the source commit and its successful real CI run. Pinned Release Please v5 creates and updates the version PR using a short-lived installation token from the organization `petauron-nova` GitHub App (`RELEASE_APP_CLIENT_ID` / `RELEASE_APP_PRIVATE_KEY`) so normal `pull_request` CI runs automatically, while release creation and publication continue using `GITHUB_TOKEN`. Review and merge that PR. Do not manually bump versions or move tags.

Publication binds the Release Please SHA, checkout, version.txt and draft target. It packages both Linux architectures, uploads to the draft, downloads and compares every asset and verifies SHA256SUMS and copies the app and dependency archives to R2 before publishing. A release remains a draft on failure; do not overwrite published assets. Daylight starts at 0.1.0. The earlier 3.0.0-alpha.1 release was never deployed and must not be distributed as the initial package. Keep that published tag unchanged. Caddy is versioned separately.

CI copies the verified archives to `releases/daylight/v<version>/` and `releases/caddy/v<version>/`; it never uploads source, site configuration or GitHub credentials. Use the existing organization secrets `R2_ACCESS_KEY_ID` and `R2_SECRET_ACCESS_KEY`, and variables `R2_BUCKET_NAME` and `CLOUDFLARE_ACCOUNT_ID`, with this repository included in their allowed scope. Keep storage credentials scoped to the intended download bucket. They are passed only to the transport step, not PR/build steps. No new tool is installed: the runner uses its existing AWS CLI. Conditional writes refuse overwrite; read-back hashes must match. For an already-published release, dispatch Release with `distribute_tag=v0.1.0`; it verifies the successful source release run and copies its existing assets without rebuilding or changing the release. The signed application catalog pins their identities. Do not put GitHub credentials in recipes or on nodes. No deployment is automatic after a source release.

After publishing a stable version from main, Daylight sends a zero-payload
`catalog-reconcile` event with a short-lived GitHub App token scoped to Catalog.
Catalog checks the published version independently and also checks for updates
on its existing schedule. The split recipe requires Agents that advertise
`native-packages` and `shared-caddy-files`. Coordinate the first signed
revision for the split format with the Vastora release. Once the node supports it, use the normal Vastora Upgrade action.

Track delivery in petauron/catalog#125. Treat the existing Caddy-only static-site application as a separate deployment identity. Do not disable downgrade checks or inflate Daylight versions to upgrade it in place. Migration must explicitly hand over the existing hostname, listeners and certificate state through the manager, with rollback, before retiring the old installation. The Center prerequisite is petauron/vastora#1124. Use the normal application Upgrade flow, then verify the English page and unchanged proxy services. No local build or test is implied by source preparation.
