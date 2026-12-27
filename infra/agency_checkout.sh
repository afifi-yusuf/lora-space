#!/bin/bash
# Puts Agency at ~/agency for infra/lsbench_setup.sh. Run from ~/lso on the GPU host.
#   bash infra/agency_checkout.sh         the exact build the published runs used: upstream ac43098
#                                         plus infra/agency/published.patch
#   bash infra/agency_checkout.sh main    current upstream main plus the branches in FIXES, which are
#                                         still in review (one that has landed is skipped)
# docs/agency.md says which build to use, and how to check it.
set -euo pipefail
REPO=https://github.com/agency-project/Agency.git
BASE=ac43098
FIXES=(yusuf/antigravity-1.5.25)  # Agency #144, for Gemini 4 Neon in Antigravity CLI
DEST=${AGENCY_DEST:-~/agency}
PATCH=$(cd "$(dirname "$0")" && pwd)/agency/published.patch
[ -e "$DEST" ] && { echo "$DEST exists; move it aside first"; exit 1; }
git clone -q "$REPO" "$DEST"
cd "$DEST"
git config user.email lsbench@localhost; git config user.name lsbench
if [ "${1:-published}" = main ]; then
  for b in "${FIXES[@]}"; do
    if git fetch -q origin "$b" 2>/dev/null; then git merge -q --no-edit FETCH_HEAD; else echo "$b: gone (merged?), skipped"; fi
  done
  echo "agency: main $(git rev-parse --short origin/main) + fixes -> $(git rev-parse --short HEAD)"
else
  git checkout -q "$BASE"
  git apply "$PATCH"
  echo "agency: $BASE + infra/agency/published.patch"
fi
