#!/bin/bash
# Multi-viewport overflow + error audit across all pages
declare -a PAGES=("index.html" "paid-advertising.html" "content-production.html" "website-development.html" "work.html" "about.html" "contact.html")
declare -a SIZES=("1440:900" "1024:768" "768:900" "390:844" "375:667")
for size in "${SIZES[@]}"; do
  W="${size%%:*}"; H="${size##*:}"
  agent-browser set viewport $W $H >/dev/null 2>&1
  for page in "${PAGES[@]}"; do
    agent-browser open "http://127.0.0.1:3000/$page" >/dev/null 2>&1
    sleep 1
    # scroll through to trigger reveals
    HEIGHT=$(agent-browser eval "document.body.scrollHeight" 2>/dev/null | tr -d '"')
    Y=0; STEP=$((H/2))
    while [ "$Y" -lt "$HEIGHT" ] 2>/dev/null; do
      agent-browser eval "window.scrollTo(0,$Y)" >/dev/null 2>&1
      Y=$((Y+STEP))
    done
    sleep 0.5
    RESULT=$(agent-browser eval "
(() => {
  window.scrollTo(300,0); const sx = window.scrollX; window.scrollTo(0,0);
  return JSON.stringify({page:'$page', w:$W, canScrollX: sx !== 0, docW: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth});
})()" 2>/dev/null | tr -d '"')
    echo "$RESULT"
  done
done
