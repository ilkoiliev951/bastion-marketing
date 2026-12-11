#!/bin/zsh
# Usage: ./cutout.sh 85 586 111 …  → banners/vials/vial-<id>.png (transparent cut-outs of the product photos)
cd "${0:A:h}"
for id in "$@"; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --virtual-time-budget=10000 --dump-dom \
    "http://peptide-store.local/wp-content/uploads/bastion-banners/tool/cutout.html?id=$id" 2>/dev/null </dev/null \
    | sed -n 's/.*data:image\/png;base64,\([^<]*\)<.*/\1/p' | base64 -D > vials/vial-$id.png
  echo "$id $(wc -c < vials/vial-$id.png)"
done
