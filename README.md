# AlephN Reciprocal License

[Read ARL 1.0](ARL-1.0.md) · [Download LICENSE.md](https://alephn.org/licenses/arl-1.0/LICENSE.md) · [Plain text](ARL-1.0.txt) · [PDF](ARL-1.0.pdf) · [Release](https://github.com/alephn-org/licenses/releases/tag/v1.0.0)

Place [LICENSE.md](templates/LICENSE.md) in the root of your project. The file includes all 11 sections and the appendix. Use the GitHub outline to jump to a heading or follow a reference such as [Section 5](ARL-1.0.md#5-limited-exceptions) to check the exceptions.

ARL permits commercial use, proprietary development, training and distillation by eligible licensees. Certain restrictions on research, competition and access to advertised AI capabilities can affect eligibility across an entity. ARL has no OSI approval. The custom reference `LicenseRef-AlephN-ARL-1.0` identifies the text in projects and software bills of materials.

## Apply from a project root

Both commands create `LICENSE.md` in a project with no existing license. Use `new` for a plain-text `LICENSE`.

The commands below use the scripts published in [this revision](https://github.com/alephn-org/licenses/tree/d192cfa5561c58f932e8e918ff48d618844e7096). Review the scripts and [checksums](https://github.com/alephn-org/licenses/blob/d192cfa5561c58f932e8e918ff48d618844e7096/SCRIPT-SHA256SUMS) before running them. Choose your platform and run the command in the project root.

**macOS or Linux**

```sh
curl -fsSL https://raw.githubusercontent.com/alephn-org/licenses/d192cfa5561c58f932e8e918ff48d618844e7096/arl.sh | sh -s -- new-md
```

**Windows PowerShell**

```powershell
& ([scriptblock]::Create((curl.exe -fsSL https://raw.githubusercontent.com/alephn-org/licenses/d192cfa5561c58f932e8e918ff48d618844e7096/arl.ps1 | Out-String))) new-md
```

To change an existing license, verify contributor permissions and preserve third-party notices. Change the final argument to `replace`. The script asks for confirmation and saves a backup. It preserves the filename and writes Markdown for a `.md` file. Earlier grants remain in effect. See the [adoption guide](HOW-TO-APPLY.md).

The scripts are distributed independently of the frozen legal texts. Regenerate them with `python3 scripts/build.py` and check them in temporary directories with `python3 scripts/test_apply.py`.

## Use version 1.0

- [How to apply ARL](HOW-TO-APPLY.md) includes file notices and examples for npm, Cargo and SPDX.
- [Release notes](RELEASE.md) explain which Markdown file to use. The root Markdown and [project copy](templates/LICENSE.md) contain the same terms and formatting.
- Use [SHA256SUMS](SHA256SUMS) to check this branch. For the [original Markdown](https://github.com/alephn-org/licenses/blob/v1.0.0/ARL-1.0.md), use the [v1.0.0 manifest](https://github.com/alephn-org/licenses/blob/v1.0.0/SHA256SUMS).

From this directory, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux. Verify against a trusted copy of the manifest. The SHA-256 digest of the English plain text is `371e104d406db6beb3c239f7fb1a78a236c6f11ebc29c1e89ba49f2962bf8f9b`.

## Version policy

The original release files and tag are fixed. The main branch may improve the layout while preserving every word and punctuation mark. A change to the terms requires public review and a separately named version. Keep earlier releases available. Later guidance cannot change the version a licensor designated. The appendix explains how to identify a grant. A project must designate its own covered material.

[RFC-0001](https://github.com/alephn-org/rfcs/blob/main/RFC-0001.md) documents the design and unresolved risks. [GitHub Discussions](https://github.com/alephn-org/rfcs/discussions) is the sole public review forum. Direct requests for additional rights to the relevant licensor. AlephN can grant permission only for rights it holds or is authorized to license.
