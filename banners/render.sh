#!/bin/zsh
# Render every banners/html/*.html to banners/<name>.png at its exact size (+ @2x for the small display sizes)
cd "${0:A:h}"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for f in html/*.html; do
  n=${f:t:r}; sz=${n##*-}; w=${sz%x*}; h=${sz#*x}
  "$CH" --headless --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=6000 --window-size=$w,$h --screenshot="$PWD/$n.png" "file://$PWD/$f" 2>/dev/null </dev/null
  if (( w < 1000 )); then
    "$CH" --headless --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=6000 --force-device-scale-factor=2 --window-size=$w,$h --screenshot="$PWD/$n@2x.png" "file://$PWD/$f" 2>/dev/null </dev/null
  fi
done
ls -la *.png
