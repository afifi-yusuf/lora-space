#!/bin/bash
# Puts Agency at ~/agency for infra/lsbench_setup.sh. Run from ~/lso on the GPU host.
#   bash infra/agency_checkout.sh         the exact build the published runs used: upstream ac43098
#                                         plus infra/agency/published.patch
#   bash infra/agency_checkout.sh main    current upstream main plus the fixes lsbench needs that are
#                                         still in review (a no-op merge once they land)
set -euo pipefail
REPO=https://github.com/agency-project/Agency.git
BASE=ac43098
FIXES=(yusuf/host-tool-long-calls yusuf/llm-backend-fixes yusuf/antigravity-1.5.25 yusuf/responses-native-echo)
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
