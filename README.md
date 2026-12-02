# Daylight

A self-contained website featuring Sugar Glider Club, a bilingual field guide in Chinese and English. Each release ships one architecture-independent static site archive (`daylight-v<version>.tar.gz`) plus separately versioned Linux Caddy dependency archives (`caddy-v<ver>-linux-{amd64,arm64}.tar.gz`) for Vastora's signed application catalog.

## Contents and operation

- `site/`: Chinese and English pages with shared local illustrations, styles and scripts. The guides, comparisons and games have individual URLs. The quiz and care record run in the browser.
- `release/caddy.json`: reviewed upstream Caddy version and archive digests.
- `scripts/package.py`: packages the static site and pinned Caddy dependencies using only the Python standard library; it verifies upstream archives before extraction.

## Shared web-server deployment

The signed release contains the read-only `site/` directory. A Vastora Agent that advertises `native-packages` and `shared-caddy-files` verifies the archive and serves that directory through its shared managed Caddy instance. The manager owns hostname matching, listeners, security headers, certificates and the combined server configuration.

Keep the site read-only and verify its package digest before publishing an update. Validate the combined configuration, load it through the existing server's configuration owner, and retain the previous site until the new site passes an actual request. Removing this website must remove only its routes, leaving the shared server and other applications running.

For ad-hoc local preview, verify `daylight-v<version>.tar.gz` and the matching `caddy` archive against `SHA256SUMS`, extract `site/`, and serve it with Caddy's static `file_server` using your own exact-host configuration.

## Updates

Edit the page, submit a PR and pass the required CI. Merge the Release Please version PR after its own CI completes. The release workflow packages the exact checked tag commit, verifies the static site archive and both Caddy dependency architectures, and publishes the draft only after checksum and R2 read-back verification succeed.

Vastora's official catalog independently verifies stable Daylight releases and
lists them in a signed revision. Once the new version appears in the catalog,
use the installed Daylight instance's normal **Upgrade** action. Proxy
applications and shared gateways are separate resources and must not be
restarted for a website content update.

Daylight follows its own independent release sequence starting from `0.1.0`;
Caddy remains separately versioned and pinned in `release/caddy.json`. (The
earlier `3.0.0-alpha.1` tag was an unused historical packaging mistake kept
unchanged as an immutable record.)

Recovery: keep the previous verified package and the application's configuration/certificate state until the new site is accepted. Use the manager's reviewed recovery for an incomplete upgrade. After successful acceptance, reverting content is a new forward release containing the previous page; never move a published tag or overwrite an existing release.

## Release policy

Daylight is open source under Apache-2.0. It contains no environment hostnames, node details or credentials. Caddy is redistributed under its included Apache-2.0 license and notices. No new runtime library is needed. Verified release files are staged in GitHub Releases. CI sends the versioned app and dependency archives to separate prefixes in the configured R2 download bucket; catalog consumers use the pinned R2 files. Never embed a GitHub credential in a catalog recipe. CI does not upload downloadable Actions artifacts.

See [RELEASING.md](RELEASING.md) for operator steps.
