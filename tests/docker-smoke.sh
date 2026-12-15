#!/usr/bin/env bash
# Run only on a disposable review checkout with no user data.
set -euo pipefail
image="spooler-review:offline-$(date +%s)-$$"
docker build --build-arg BUILDPLATFORM="$(docker version --format '{{.Server.Os}}/{{.Server.Arch}}')" -q -t "$image" .
cid=$(docker run --network none -d "$image")
cleanup() {
  docker rm -f "$cid" >/dev/null
  docker image rm "$image" >/dev/null
}
trap cleanup EXIT
for _ in $(seq 1 60); do
  if docker exec "$cid" python -c '
import json, urllib.request, websockets
from pathlib import Path
assert Path("web/build/index.html").is_file()
assert Path("printer_options.py").is_file()
assert websockets.__version__ == "17.1"
with urllib.request.urlopen("http://127.0.0.1:8080/api/health",timeout=3) as stream:
    payload = json.load(stream)
assert payload["status"] == "ok"
assert payload["version"] == json.loads(Path("changelog.json").read_text())[0]["version"]
' 2>/dev/null; then
    echo "Offline health, version, helper, websockets and frontend verified"
    exit 0
  fi
  sleep 1
done
echo "Offline health check failed" >&2
exit 1
