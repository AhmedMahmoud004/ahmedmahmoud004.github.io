#!/usr/bin/env bash
# نشر تلقائي: يسحب المحتوى من الموقع الأساسي، يبني الملفات الثابتة، وينشر على
# GitHub Pages وNetlify وCloudflare Pages. لا ينشر شيئًا لو البناء فشل.
set -euo pipefail

say() { printf '%s %s\n' "$(date -u +%H:%M:%SZ)" "$*"; }

say "fetch content snapshot"
curl -fsSL --retry 3 --retry-delay 5 --max-time 120 "$SNAPSHOT_URL" -o /tmp/content.zip
unzip -o -q /tmp/content.zip -d .
test -s site.db
say "site.db bytes: $(wc -c < site.db)"

say "build"
python3 build.py
pages=$(find . -maxdepth 2 -name '*.html' -not -path './.git/*' | wc -l)
echo "html files: $pages"
test "$pages" -ge 400
test -s assets/style.css
test -s assets/speak.js
grep -q 'speak.js' ar/index.html
say "build validated ($pages pages)"

hash=$(find . -name '*.html' -not -path './.git/*' -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -d' ' -f1)
say "content hash: $hash"
if [ -f .deploy-hash ] && [ "$(cat .deploy-hash)" = "$hash" ]; then
  say "no content change since the last publish, nothing to do"
  exit 0
fi

say "prepare publish directory"
rm -rf /tmp/dist && mkdir -p /tmp/dist
cp -a ./*.html /tmp/dist/
for f in robots.txt sitemap.xml _headers sw.js .nojekyll b7f3c9a2e5d6481f9a0c3b7d2e6f4a81.txt; do
  [ -e "$f" ] && cp -a "$f" /tmp/dist/
done
for d in */ ; do
  case "$d" in
    instance/|dist/|.git/|.github/|tools/|__pycache__/) continue ;;
  esac
  cp -a "$d" /tmp/dist/
done
rm -rf /tmp/dist/assets/instance /tmp/dist/assets/dist /tmp/dist/assets/__pycache__
test -s /tmp/dist/assets/speak.js
test -s /tmp/dist/ar/index.html
say "publish dir: $(du -sh /tmp/dist | cut -f1), $(find /tmp/dist -maxdepth 1 -type d | wc -l) top-level dirs"

say "deploy netlify"
npx --yes netlify-cli@17.38.1 deploy --dir=/tmp/dist --prod --site "$NETLIFY_SITE_ID" --message "auto deploy ${GITHUB_SHA:0:7}"

say "deploy cloudflare pages"
npx --yes wrangler@3.99.0 pages deploy /tmp/dist --project-name=egyptian-blind-tech-site --branch=main --commit-dirty=true

say "commit for github pages"
git config user.name "auto-deploy"
git config user.email "auto-deploy@users.noreply.github.com"
echo "$hash" > .deploy-hash
printf '{"last_success_utc":"%s","hash":"%s","pages":%s,"run":"%s"}\n' \
  "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$hash" "$pages" "${GITHUB_SHA:-local}" > deploy-status.json
git add -A
if git diff --cached --quiet; then
  say "nothing to commit for git"
else
  git commit -m "auto publish: content $(date -u +%Y-%m-%dT%H:%MZ)"
  git push
  say "pushed"
fi
say "done"
