# Daylight

A self-contained static website featuring Sugar Glider Club, a bilingual field guide in Chinese and English. Each release ships a single architecture-independent static archive (`daylight-v<version>.tar.gz`) containing only the website files, license, documentation, and checksum manifest.

## Contents

- `site/`: Chinese and English pages with shared local illustrations, styles, and scripts. The guides, comparisons, and games have individual URLs. The quiz and care record run in the browser.
- `scripts/package.py`: packages the static site using only the Python standard library.
- `scripts/publish_r2.py`: verifies GitHub Release assets and copies the versioned archive to R2.

## Deployment

The signed release contains the read-only `site/` directory and carries no binaries or runtime configuration. Vastora Agents advertising `native-packages` and `shared-caddy-files` verify the archive and serve `site/` through the host's platform-managed shared Caddy instance. The host platform owns listeners, hostname matching, security headers, TLS certificates, and Caddy lifecycle.

For ad-hoc local preview, verify `daylight-v<version>.tar.gz` against `SHA256SUMS`, extract `site/`, and serve it with any static HTTP file server.

## Updates

Edit the site, submit a PR, and pass required CI. Merge the Release Please version PR after its own CI completes. The release workflow packages the exact checked tag commit, verifies checksums and R2 read-back, and publishes the draft only after verification succeeds.

Vastora's official catalog independently verifies stable Daylight releases and lists them in a signed revision. Once the new version appears in the catalog, use the installed Daylight instance's normal **Upgrade** action. Proxy applications and shared gateways are separate resources and must not be restarted for a website content update.

Daylight follows its own independent release sequence starting from `0.1.0`. (The earlier `3.0.0-alpha.1` tag was an unused historical packaging mistake kept unchanged as an immutable record.)

## Release policy

Daylight is open source under Apache-2.0. It contains no environment hostnames, node details, credentials, or third-party runtime binaries. Verified release files are staged in GitHub Releases and copied to `releases/daylight/v<version>/` in the configured R2 download bucket; catalog consumers use the pinned R2 archive. Never embed a GitHub credential in a catalog recipe. CI does not upload downloadable Actions artifacts.

See [RELEASING.md](RELEASING.md) for operator steps.
