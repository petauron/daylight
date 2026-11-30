# Daylight

A self-contained website featuring Sugar Glider Club, an English-first field guide with a Chinese edition. Daylight packages its page and a pinned Caddy runtime into one immutable Linux release. It runs independently; Vastora can install and upgrade the same release through its signed application catalog.

## Contents and operation

- `site/index.html`: the complete bilingual field guide, including CSS and embedded illustrations. It covers coat markings, wild behaviour, care, articles, a reveal-answer quiz, and a printable record. The page works without scripts, submitted forms, remote assets or a backend.
- `main.go`: inserts the packaged page into an exact-host root HTML response, then runs the bundled Caddy. It preserves the deployment's listeners, host matching, TLS, certificate storage, security headers and health checks.
- `examples/site.json`: a loopback-only example configuration.
- `release/caddy.json`: reviewed upstream Caddy version and archive digests.
- `scripts/package.py`: packages both CPU architectures using only Go and Python standard libraries; it verifies upstream archives before extraction.

Download the release for Linux amd64 or arm64 and verify `SHA256SUMS`. Extract it into an application-owned directory, then run:

```sh
./daylight version
./daylight validate --config examples/site.json
./daylight run --config examples/site.json
```

The example listens on `127.0.0.1:8080`, serves `/` only for `example.com`, and offers a private `/healthz`. Configure your own exact hostname and TLS through the Caddy JSON when using Daylight independently. Keep Caddy administration disabled; do not expose this example as a management service.

Daylight never downloads code at startup, uses a shell command, looks up Caddy through PATH, or modifies the source configuration. Missing/invalid configuration fails closed. Certificates remain in the configured persistent Caddy store. The website process and its child stay within the same systemd resource limits when managed by Vastora.

## Shared web-server deployment

New releases also contain the exact `site/index.html` embedded in the standalone
launcher. A deployment manager can verify the archive and serve this file with
an existing Caddy instance. This mode needs no running Daylight process and no
second Caddy instance. The manager owns hostname matching, listeners, security
headers, certificates and the combined server configuration; the page never
contains deployment configuration or executable hooks.

Keep the page read-only and verify its package digest before publishing an
update. Validate the combined configuration, load it through the existing
server's configuration owner, and retain the previous page until the new page
passes an actual request. Removing this website must remove only its routes,
leaving the shared server and other applications running. The standalone
`daylight run` command remains available for independent deployments.

## Updates

Edit the page, submit a PR and pass the required CI. Merge the Release Please version PR after its own CI completes. The release workflow packages the exact checked tag commit, verifies the archives, and publishes the draft only when both archives and checksums are confirmed.

A website release does not update a running instance. Review its source commit, build record and checksums in the catalog recipe, publish the signed catalog, then use the installed Daylight instance's normal **Upgrade** action for later Daylight releases. Migrating an older Caddy-only static-site installation requires an explicit handover; it is not an in-place version downgrade. Preserve its hostname, listeners and certificate storage during that handover. Proxy applications and shared gateways are separate resources and must not be restarted for a website content update.

Daylight starts at `0.1.0` and follows its own release sequence. Caddy remains separately pinned in `release/caddy.json`; its version is not the website package version. The earlier `3.0.0-alpha.1` numbering was a packaging mistake and was never deployed. Its published tag and assets remain historical records. Do not use a larger website version to work around a manager's upgrade check: the older Caddy-only static-site application requires an explicit migration to the independent Daylight package.

Historical deployment records may retain earlier inline page content, but the running website always serves the current package's page, never those historical bodies. The reviewed recipe removes the obsolete HTML input; the Center migration prerequisite is tracked in [catalog #125](https://github.com/petauron/catalog/issues/125).

Recovery: keep the previous verified package and the application's configuration/certificate state until the new site is accepted. Use the manager's reviewed recovery for an incomplete upgrade. After successful acceptance, reverting content is a new forward release containing the previous page; never move a published tag or overwrite an existing release.

## Release policy

Daylight is open source under Apache-2.0. It contains no environment hostnames, node details or credentials. Caddy is redistributed under its included Apache-2.0 license and notices. No new runtime library is needed. Verified release files are staged in GitHub Releases. CI sends the two archives directly to the configured R2 download bucket; catalog consumers use the pinned R2 files. Never embed a GitHub credential in a catalog recipe. CI does not upload downloadable Actions artifacts.

See [RELEASING.md](RELEASING.md) for operator steps.
