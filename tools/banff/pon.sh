set -e
cd /home/claude/golf/bf; mkdir -p /home/claude/golfinger/campos/bf; for t in A B C D E F G H; do cp bf$t.json /home/claude/golfinger/campos/bf/N$t.json; done; cp alrededor.json suelo.webp costa.webp /home/claude/golfinger/campos/bf/; cp hoyosN.json en_bf.json /home/claude/golfinger/tools/patches/p152/
cd /home/claude/golfinger; git show 5dd572b:index.html > index.html; python3 tools/patches/patch152.py index.html; python3 tools/patches/patch153.py index.html; python3 tools/patches/patch154.py index.html; python3 tools/patches/patch155.py index.html
