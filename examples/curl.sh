#!/usr/bin/env bash
# Snapchat API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Snapchat API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh profile fcbarcelona    # 账号短名 / a username
#   bash examples/curl.sh stories fcbarcelona
#   bash examples/curl.sh user_posts fcbarcelona
#   bash examples/curl.sh video "<video url>"    # posts 结果里的 url / the url from a posts result
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <profile|stories|user_posts|video> <value>"}
value=${2:?"value: a username or a Spotlight url"}

case "$action" in
  profile | stories | user_posts) params="{\"username\":\"$value\"}" ;;
  video)                          params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use profile, stories, user_posts or video)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"snapchat\",\"action\":\"$action\",\"params\":$params}"
echo
