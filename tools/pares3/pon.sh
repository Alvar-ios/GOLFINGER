set -e
cd /home/claude/golf/p3; python3 holes_mu.py >/dev/null; cp out/W*.json out/W*.webp /home/claude/golfinger/campos/mu/
cd /home/claude/golfinger; git show HEAD:index.html > index.html; python3 tools/patches/patch140.py index.html
