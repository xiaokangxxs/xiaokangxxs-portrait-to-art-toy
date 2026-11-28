#!/usr/bin/env bash
# Run from a clean checked-out repository with GitHub CLI.
set -euo pipefail
cd "$(dirname "$0")/.."
repo=xiaokangxxs/xiaokangxxs-portrait-to-art-toy
version=$(cat VERSION)
command -v gh >/dev/null || { echo 'Install GitHub CLI first: https://cli.github.com/'; exit 1; }
gh auth status
[[ $(gh api user --jq .login) == xiaokangxxs ]] || { echo 'Wrong GitHub account'; exit 1; }
python -m unittest discover -s tests -v
gh repo view "$repo" --json url,visibility
# Do not push unpublished user inputs or overwrite existing releases.
if gh release view "v$version" --repo "$repo" >/dev/null 2>&1; then echo 'Release already exists'; exit 0; fi
gh release create "v$version" --repo "$repo" --target main --title "v$version" --notes-file CHANGELOG.md
gh release view "v$version" --repo "$repo" --json url,tagName
