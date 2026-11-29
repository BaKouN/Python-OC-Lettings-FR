#!/usr/bin/env bash
# Start the production image and check it serves the site, its static files
# and a working admin login. Usage: scripts/smoke_test.sh <image>
set -euo pipefail

IMAGE="$1"
PORT=8099
BASE="http://localhost:$PORT"
JAR="$(mktemp)"
NAME="oc-lettings-smoke-$$"
ADMIN_PASSWORD="smoke-test-admin-$$-$RANDOM"

cleanup() {
    docker rm -f "$NAME" > /dev/null 2>&1 || true
    rm -f "$JAR"
}
trap cleanup EXIT

docker run -d --name "$NAME" -p "$PORT:8000" \
    -e SECRET_KEY=smoke-test-only -e ALLOWED_HOSTS=localhost \
    -e ADMIN_PASSWORD="$ADMIN_PASSWORD" \
    "$IMAGE" > /dev/null

for _ in $(seq 30); do
    curl -fs -o /dev/null "$BASE/" && break
    sleep 1
done

check() {
    local expected="$1" path="$2"
    local status
    status="$(curl -s -o /dev/null -w '%{http_code}' "$BASE$path")"
    if [ "$status" != "$expected" ]; then
        echo "FAIL $path: expected $expected, got $status"
        docker logs "$NAME" | tail -20
        exit 1
    fi
    echo "ok   $status $path"
}

check 200 /
check 200 /lettings/
check 200 /lettings/1/
check 200 /profiles/
check 200 /profiles/HeadlinesGazer/
check 404 /lettings/999/

css="$(curl -fs "$BASE/" | grep -o '/static/css/styles\.[0-9a-f]*\.css' | head -1)"
[ -n "$css" ] || { echo "FAIL no hashed stylesheet in the home page"; exit 1; }
check 200 "$css"

# Log in as admin with the given password and print the HTTP status
# (302 = logged in). The login writes a session, so it also fails if the
# database is read-only.
admin_login() {
    rm -f "$JAR"
    curl -fs -c "$JAR" -o /dev/null "$BASE/admin/login/"
    local token
    token="$(awk '$6 == "csrftoken" { print $7 }' "$JAR")"
    curl -s -o /dev/null -w '%{http_code}' -b "$JAR" -c "$JAR" \
        -H "Referer: $BASE/admin/login/" \
        --data-urlencode "csrfmiddlewaretoken=$token" \
        --data-urlencode "username=admin" \
        --data-urlencode "password=$1" \
        --data-urlencode "next=/admin/" \
        "$BASE/admin/login/"
}

status="$(admin_login 'Abc1234!')"
[ "$status" = 200 ] || { echo "FAIL the public demo password still logs in: got $status"; exit 1; }
echo "ok   demo password refused"

status="$(admin_login "$ADMIN_PASSWORD")"
[ "$status" = 302 ] || { echo "FAIL admin login: got $status"; docker logs "$NAME" | tail -20; exit 1; }
check_admin="$(curl -s -o /dev/null -w '%{http_code}' -b "$JAR" "$BASE/admin/")"
[ "$check_admin" = 200 ] || { echo "FAIL admin dashboard: got $check_admin"; exit 1; }
echo "ok   admin login with ADMIN_PASSWORD"

echo "Smoke test passed for $IMAGE"
