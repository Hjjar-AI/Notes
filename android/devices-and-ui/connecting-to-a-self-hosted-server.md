# Connect an Android app to a self-hosted HTTPS server

## Configure without editing source

Keep an ignored `deployment.properties` with the HTTPS origin (scheme, host and optional port, no path) and the path to the **public** certificate. A preparation script turns it into generated resources and a Network Security Config. Server secrets and service-account keys never go into the app.

## Trust rules

- Scope custom trust to the exact server host. Other hosts keep the system certificate authorities.
- Reject cleartext. Keep hostname and validity checks. Never add a trust-all manager.
- An IP-address certificate must list the IP as a Subject Alternative Name.
- Trusting your own issuing CA lets you renew the server certificate without an app update. Replacing a directly trusted certificate needs the app updated first.
- Declarative Network Security Config needs Android 7 (API 24).

## Validation builds

Before the server exists, allow a clearly marked debug build that uses a reserved, unreachable address with networking blocked. It proves compilation only. Reject validation builds in release tooling.

## Firebase and deep links

`google-services.json` is the client file and differs from the private server service-account key. Skip the Firebase plugin cleanly when it is absent. Verified App Links need a domain, a publicly trusted certificate and `/.well-known/assetlinks.json` with the signing fingerprint.

*From project documents supplied on 23 December 2026; not re-tested here.*

[Android index](../README.md)
