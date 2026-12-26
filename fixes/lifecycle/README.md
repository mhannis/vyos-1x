# Edge shutdown ordering and neighbor resolution

These opt-in changes target the pinned R20 VyOS base. OpenAI Codex assisted
with implementation and testing. The matching private build installs the unit
drop-in and adds the existing arping plugin to the enabled plugin list.

## Shutdown

vyos-configd opts out of automatic systemd dependencies for early startup.
Restore just the two shutdown relationships. Conflicts makes shutdown request
a stop. Before orders that stop before the shutdown target can start. The
existing ordering with vyos-router is retained, so the router stops first.
The drop-in changes neither the normal stop timeout nor the signal policy.
It does not modify the overlay root, bootloader or unmount procedure.

Install 50-configd-shutdown.conf in the image under
/usr/lib/systemd/system/vyos-configd.service.d/. On boot check the effective
dependencies with systemctl show and verify both services with systemd-analyze
verify. Check the service exit status on hardware and use the serial console
to time the shutdown phase separately from firmware and initialization.

## Neighbor resolution

The existing VPP arping plugin resolves one specified peer on a specified
interface using ARP for IPv4 or neighbor solicitation for IPv6. It is idle
until called. Use it for known adjacent hosts at service readiness, after
the interface has its address. Check the actual neighbor table before using
the path. Do not assume a previous MAC survived port recreation.

The example uses documentation addresses in a disposable TAP fixture.

```sh
vppctl arping 192.0.2.2 tap16 repeat 1
vppctl arping 2001:db8:16::2 tap16 repeat 1
vppctl show ip neighbors
```

known-peer-test.sh is test-only. The paired cold test keeps the original
first-packet behavior visible. No automatic peer discovery list, static MAC
entries, test credentials or scheduled probes are installed by the image.
A previously unknown client may still see an initial miss during resolution.
