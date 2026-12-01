# Daylight

A self-contained website featuring Sugar Glider Club, a bilingual field guide in Chinese and English. Each Linux architecture has one Daylight archive for the site and launcher, plus a separately versioned Caddy dependency. It runs independently and can also be managed through Vastora's signed application catalog.

## Contents and operation

- `site/`: Chinese and English pages with shared local illustrations, styles and scripts. The guides, comparisons and games have individual URLs. The quiz and care record run in the browser.
- `main.go`: attaches the packaged site to an exact-host route and runs the separately installed Caddy file server. The deployment owns listeners, TLS, certificate storage and health checks.
- `examples/site.json`: a loopback-only example configuration.
- `release/caddy.json`: reviewed upstream Caddy version and archive digests.
- `scripts/package.py`: packages both CPU architectures using only Go and Python standard libraries; it verifies upstream archives before extraction.

Download the Daylight and Caddy archives for the same Linux architecture. The
release's `release.json` identifies the exact Caddy version. Verify both files
against `SHA256SUMS`. Extract the Daylight archive into an application-owned
directory, then extract the `caddy` member from the Caddy archive into that same
directory so it is next to `daylight`. Keep the Caddy archive with its license
and notices. Run the launcher from that directory:

```sh
./daylight version
./daylight validate --config examples/site.json
./daylight run --config examples/site.json
```

The example listens on `127.0.0.1:8080`, serves the site for `example.com`, and offers a private `/healthz`. Configure your own exact hostname and TLS through the Caddy JSON when using Daylight independently. Keep Caddy administration disabled.

Daylight never downloads code at startup, uses a shell command, looks up Caddy through PATH, or modifies the source configuration. Missing/invalid configuration fails closed. Certificates remain in the configured persistent Caddy store. The website process and its child stay within the same systemd resource limits when managed by Vastora.

## Shared web-server deployment

The signed release contains the site directory served by the standalone
launcher. A Vastora Agent that advertises `shared-caddy-files` verifies the
archive and serves that directory through its existing Caddy instance. The
manager owns hostname matching, listeners, security headers, certificates and
the combined server configuration.

Keep the site read-only and verify its package digest before publishing an
update. Validate the combined configuration, load it through the existing
server's configuration owner, and retain the previous site until the new site
passes an actual request. Removing this website must remove only its routes,
leaving the shared server and other applications running. The standalone
`daylight run` command remains available for independent deployments.

## Updates

Edit the page, submit a PR and pass the required CI. Merge the Release Please version PR after its own CI completes. The release workflow packages the exact checked tag commit, verifies the archives, and publishes the draft only when both architectures of the app and dependency pass checksum verification.

Vastora's official catalog independently verifies stable Daylight releases and
lists them in a signed revision. Once the new version appears in the catalog,
use the installed Daylight instance's normal **Upgrade** action. Migrating an
older Caddy-only static-site installation requires an explicit handover.
Preserve its hostname, listeners and certificate storage during the handover.
Proxy applications and shared gateways are separate resources and must not be
restarted for a website content update.

Daylight starts at `0.1.0` and follows its own release sequence. Caddy remains separately pinned in `release/caddy.json`; its version is not the website package version. The earlier `3.0.0-alpha.1` numbering was a packaging mistake and was never deployed. Its published tag and assets remain historical records. Do not use a larger website version to work around a manager's upgrade check: the older Caddy-only static-site application requires an explicit migration to the independent Daylight package.

Historical deployment records may retain earlier inline page content, but the running website always serves the current package's page, never those historical bodies. The reviewed recipe removes the obsolete HTML input; the Center migration prerequisite is tracked in [catalog #125](https://github.com/petauron/catalog/issues/125).

Recovery: keep the previous verified package and the application's configuration/certificate state until the new site is accepted. Use the manager's reviewed recovery for an incomplete upgrade. After successful acceptance, reverting content is a new forward release containing the previous page; never move a published tag or overwrite an existing release.

## Release policy

Daylight is open source under Apache-2.0. It contains no environment hostnames, node details or credentials. Caddy is redistributed under its included Apache-2.0 license and notices. No new runtime library is needed. Verified release files are staged in GitHub Releases. CI sends the versioned app and dependency archives to separate prefixes in the configured R2 download bucket; catalog consumers use the pinned R2 files. Never embed a GitHub credential in a catalog recipe. CI does not upload downloadable Actions artifacts.

See [RELEASING.md](RELEASING.md) for operator steps.
