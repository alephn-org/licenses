# AlephN Reciprocal License

This repository holds the authoritative release files for ARL 1.0. The designated English terms govern, subject to Section 11. Use the [plain text](ARL-1.0.txt) for copying and comparison. The [Markdown edition](ARL-1.0.md) and [print edition](ARL-1.0.pdf) present the same terms.

ARL permits commercial use, proprietary development, training and distillation by eligible licensees. Certain restrictions on research, competition and access to advertised AI capabilities can affect eligibility across an entity. ARL has no OSI approval. The custom reference `LicenseRef-AlephN-ARL-1.0` identifies the text in projects and software bills of materials.

## Apply from a project root

In your project root, run `curl -fsSL https://alephn.org/arl.sh | sh -s -- new` on macOS or Linux. In Windows PowerShell, run `& ([scriptblock]::Create((curl.exe -fsSL https://alephn.org/arl.ps1 | Out-String))) new`. Use `replace` in place of `new` to confirm an authorized change and back up the prior file. See the [adoption guide](HOW-TO-APPLY.md) and [script checksums](SCRIPT-SHA256SUMS).

The scripts are distributed independently of the frozen legal texts. Regenerate them with `python3 scripts/build.py` and check them in temporary directories with `python3 scripts/test_apply.py`.

## Use version 1.0

- [How to apply ARL](HOW-TO-APPLY.md) includes file notices and examples for npm, Cargo and SPDX.
- [Read the terms online](https://alephn.org/licenses/arl-1.0/) or [compare the text file](https://alephn.org/licenses/arl-1.0/legalcode.txt).
- [Release notes](RELEASE.md) describe the scope of `v1.0.0`. [SHA256SUMS](SHA256SUMS) identifies the three release files.

From this directory, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux. Verify against a trusted copy of the manifest. The SHA-256 digest of the English plain text is `371e104d406db6beb3c239f7fb1a78a236c6f11ebc29c1e89ba49f2962bf8f9b`.

## Version policy

Keep the versioned files and release tag fixed. A change to the terms requires public review and a separately named version. Keep earlier releases available. Later guidance cannot change the version a licensor designated. The appendix explains how to identify a grant. A project must designate its own covered material.

[RFC-0001](https://alephn.org/rfc/0001/) documents the design and unresolved risks. [GitHub Discussions](https://github.com/alephn-org/rfcs/discussions) is the sole public review forum. Direct requests for additional rights to the relevant licensor. AlephN can grant permission only for rights it holds or is authorized to license.
