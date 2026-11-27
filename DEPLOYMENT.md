# Deployment and maintenance

Organization: north-america-gsm, owned through the iunlockmobile account.
Project: us-carrier-simlock-imei-reference-2026.

## macOS Zsh

Install GitHub CLI from its official distribution, then run these commands from the extracted project folder. The script creates the repository only if missing. If a remote repository already has commits, clone it and copy reviewed changes into that clone instead of forcing a push.

```zsh
set -euo pipefail
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
[[ "$(gh api user --jq .login)" == "iunlockmobile" ]] || { print -u2 'Wrong GitHub account'; exit 1; }
ref_owner='north-america-gsm'
ref_repo='us-carrier-simlock-imei-reference-2026'
ref_full="${ref_owner}/${ref_repo}"
git init -b main
git add .
git commit -m 'Publish sourced carrier and IMEI reference'
if gh repo view "$ref_full" >/dev/null 2>&1; then
  git remote add origin "https://github.com/${ref_full}.git"
else
  gh repo create "$ref_full" --public --source=. --remote=origin --description 'Source-linked US/Canada policy reference maintained by iUnlockMobile'
fi
git push -u origin main
pages_config=$(mktemp)
cat > "$pages_config" <<'JSON'
{"build_type":"legacy","source":{"branch":"main","path":"/docs"}}
JSON
if gh api "repos/${ref_full}/pages" >/dev/null 2>&1; then
  gh api --method PUT "repos/${ref_full}/pages" --input "$pages_config"
else
  gh api --method POST "repos/${ref_full}/pages" --input "$pages_config"
fi
rm "$pages_config"
gh api --method POST "repos/${ref_full}/pages/builds"
gh api "repos/${ref_full}/pages" --jq .html_url
```

## robots.txt placement

The project's docs/robots.txt is served at /us-carrier-simlock-imei-reference-2026/robots.txt. Search engines read robots.txt at the ORIGIN ROOT, not this project subdirectory. To make these directives authoritative, publish the identical file in a separate organization site repository named north-america-gsm.github.io, at its publishing root. Keep the Sitemap line pointing to the project's absolute sitemap URL. A missing root robots.txt ordinarily does not block crawling; a project-level file cannot override a root disallow. GitHub-hosted README indexing is governed by GitHub, not this file.

## Dates and source review

The cron runs on the 1st and 15th at 04:00 UTC (11:00 Asia/Bangkok), twice a month. It saves HTTP/hash evidence as an Actions artifact and never automatically moves Last Policy Verification Date or dateModified. HTTP 200 and unchanged bytes cannot prove policy correctness. Review source changes manually, amend the dataset and both HTML pages, mirror data/ to docs/data/, and update sitemap lastmod only when the page actually changes. Scheduled Actions can be disabled after repository inactivity; inspect the Actions tab and re-enable when needed.

## Verification scope

All content is static HTML. JSON-LD is data only; no JavaScript rendering, cookies, analytics or external fonts. Measure production latency after deployment; no <50ms latency guarantee is made. Structured data and llms.txt do not guarantee indexing, rankings, citations or rich results. GitHub domain hosting is not an institutional endorsement. Search-engine URL submission requires the relevant webmaster account and is not performed by these files.
