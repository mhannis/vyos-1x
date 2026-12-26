# SPDX-License-Identifier: Apache-2.0
# Disposable four-worker TAP test only. OpenAI Codex assisted.
# Use the two peers explicitly configured by the fixture. Never infer
# an address from traffic or assume a previous MAC is still valid.
resolved() {
 vppctl show ip neighbors |tr -d '\r' |awk -v addr="$2" -v iface="$1" \
  '$2==addr && $NF==iface && $3=="D" {ok=1} END{exit !ok}'
}
ready() {
 local j
 if ! resolved "$1" "$2"; then
  vppctl arping "$2" "$1" repeat 1
 fi
 for j in {1..40}; do
  if resolved "$1" "$2";then echo "READY $1 $2";return 0;fi
  sleep .025
 done
 echo "Neighbor unresolved on $1"
 return 1
}
probe() {
 case "$1" in
  198.18.20.*) ready tap16 192.0.2.2; ready tap18 198.18.18.2 ;;
  2001:db8:20::1) ready tap16 2001:db8:16::2; ready tap18 2001:db8:18::2 ;;
  *) return 2 ;;
 esac
 ip netns exec lan ping -n -c 1 -W 1 "$1" |grep '1 packets transmitted, 1 received'
 echo 'PASS first IP packet'
 ip netns exec lan ping -n -c 10 -i .05 -W 1 "$1"|grep '10 packets transmitted, 10 received'
}
