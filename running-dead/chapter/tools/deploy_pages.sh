#!/bin/bash
# usage: ./deploy_pages.sh cN — 러닝 데드 앱 파일만 pages 브랜치 루트에 올린다. monster/ (더 몬스터)는 절대 건드리지 않는다.
set -e
V=$1; W=/tmp/claude-0/-home-user-s/00d7189f-2eed-555b-ab9b-cdfa14096266/scratchpad/pagesw
cd $W
git fetch -q origin pages && git reset -q --hard origin/pages
for f in game.html index.html manifest.webmanifest icon-180.png icon-192.png icon-512.png version.txt; do git rm -qf --ignore-unmatch "$f"; done
cp /home/user/s/running-dead/chapter/app/game.html /home/user/s/running-dead/chapter/app/index.html /home/user/s/running-dead/chapter/app/manifest.webmanifest /home/user/s/running-dead/chapter/app/icon-*.png /home/user/s/running-dead/chapter/app/version.txt .
git add game.html index.html manifest.webmanifest icon-180.png icon-192.png icon-512.png version.txt
git diff --cached --name-only | grep -q '^monster/' && { echo "monster/ 변경 감지 — 중단"; exit 1; }
git commit -qm "배포: $V"
for i in 1 2 3 4; do git push -q origin pages && break; git fetch -q origin pages && git rebase -q origin/pages; sleep $((i*2)); done
git log --oneline -2
