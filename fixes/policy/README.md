# Candidate VyOS IPv4 policy support

These changes need the matching [VPP candidate plugins](https://github.com/mhannis/vyos-edge-build/tree/main/fixes/policy).
Use one layout. Both include the earlier NAT44 protocol key fix.

* `rolling.patch` is a source diff against vyos/vyos-1x 879ddc3b32f6bc39e50c897b29afe77f919a80dd. Build the CLI definitions through the normal VyOS generator.
* `installed.patch` targets a disposable unpacked, unmodified R16 root with the Edge feed integration. It includes generated-style template entries. Check input.sha256 before application and output.sha256 afterwards. Never patch a running router.
* The locked R16 builds are unchanged. No standalone helper or polling service is required. Configuration uses native VyOS config-mode Python and VPP. Packet processing runs in C.

## Candidate configuration fragments

The examples show independent settings. They omit the base interfaces, ACL attachment and routing configuration. Do not paste them into a production system.

```text
set vpp nat nat44 interface inside eth1
set vpp nat nat44 interface outside eth0
set vpp nat nat44 address-pool translation interface eth0
set vpp nat nat44 static rule 10 external interface eth0
set vpp nat nat44 static rule 10 external port 8443
set vpp nat nat44 static rule 10 local address 192.0.2.2
set vpp nat nat44 static rule 10 local port 9080
set vpp nat nat44 static rule 10 protocol tcp
set vpp nat nat44 static rule 20 external interface eth0
set vpp nat nat44 static rule 20 external port 8443
set vpp nat nat44 static rule 20 local address 192.0.2.2
set vpp nat nat44 static rule 20 local port 9080
set vpp nat nat44 static rule 20 protocol udp
```

The external selector accepts one literal address or one outside interface.
The latter requires its translation pool on the same interface. It supports TCP and UDP port mappings only. Keep any WAN firewall permissions separate. An ACL containing an old literal IP will not follow a lease change.

```text
set vpp acl ip tag-name CLIENTS rule 20 action reject
set vpp acl ip tag-name CLIENTS rule 20 source prefix 192.0.2.0/24
set vpp acl ip tag-name CLIENTS rule 20 destination prefix 198.51.100.2/32
set vpp acl ip tag-name CLIENTS rule 20 protocol all
set vpp acl ip tag-name CLIENTS rule 20 log
```

The reject action uses an underlying deny. Attach only on IPv4 routed ingress.
Direct clients on the primary IPv4 subnet can receive TCP resets or UDP port unreachables. Unsupported packets silently drop. Logging is optional on deny, reject, permit and permit-reflect. An established state may skip rule lookup. Event loss is counted. Inspect with `show acl-plugin policy` in VPP and `journalctl -t vpp-acl` in the guest. Feed-generated pages do not inherit unrelated rule metadata.

```text
set vpp nat nat44 interface output-feature
set vpp nat nat44 interface block-source 192.0.2.2
```

Optional output NAT translates at a single outside egress after route selection. It changes the scope of translation for routed traffic on that interface. Review every other inside network and exemption first. The guard denies that original source on this outside interface before translation. The source still needs a separate route policy to use its intended path. The guard is a single IPv4 host restriction. It cannot cover IPv6, DNS proxies, other WANs or a source already translated elsewhere.

Use `show nat44 source-guard`, `show nat44 interfaces` and `show interface features eth0` in VPP. Qualify the resulting configuration through CLI commit, restart, reboot and upgrade before deployment.

OpenAI Codex assisted with implementation and testing. Changes to VyOS files retain their upstream license.
