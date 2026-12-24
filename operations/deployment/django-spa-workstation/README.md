# Django and SPA Deployment on a Workstation

A project-agnostic reference for user-owned nginx, gunicorn and TLS.

[Deployment index](../README.md)

## Document purpose

This is a runbook for deploying a Django application (with an optional
pre-built single-page frontend) on a machine you control, **without
root, without systemd, and without a public domain name**. It covers:

- Architecture and threat model decisions
- One-time project preparation
- TLS certificate options and trade-offs
- A user-owned nginx + gunicorn launcher
- Desktop integration (app menu launchers)
- Networking and port forwarding
- Day-to-day operation
- A structured troubleshooting reference
- The security model behind self-signed certs

It is written to be re-applied to any similar project. Where a step is
Django-specific, it is marked. Where a step assumes a particular project
layout, the assumption is stated so it can be adapted.

## Contents

Section and appendix numbers in the text refer to this table.

| Sections | File |
| --- | --- |
| Sections 1–3 | [Concepts, prerequisites and project preparation](setup.md) |
| Sections 4 and 10 | [TLS certificates and security model](tls-and-security-model.md) |
| Sections 5, 6 and appendices A–C | [Launcher script and desktop integration](launcher-and-desktop.md) |
| Sections 7, 8 and appendices D–F | [Networking and daily operation](networking-and-operation.md) |
| Section 9 | [Troubleshooting](troubleshooting.md) |
| Extras | [nginx hardening and configuration reference](nginx-hardening.md) |
