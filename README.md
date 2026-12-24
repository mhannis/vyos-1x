# Edge configuration integration

**R16 configuration reference** - [Saved 680 and 3400 tuning excerpts](docs/r16/README.md) and the [R16 tuning guide](https://github.com/mhannis/vyos-edge-build/blob/main/TUNING.md). These examples are separate from the packaged profiles below.

This downstream companion to [vyos-edge-build](https://github.com/mhannis/vyos-edge-build) owns the Edge profiles, systemd drop-ins, and native Go feed client and tests. The official vyos-1x package comes from the signed ISO. Its pinned version is 999.0-15619-g91f53e9df. R5 applies two reviewed diffs to the pinned VyOS ACL and image installation commands during ISO assembly. The optional upstream remote is https://github.com/vyos/vyos-1x.

The 680 and 3400 directories select QAT, receive placement, outbound worker and IPv4 MSS settings. The identity, role, local accepted and candidate lists, and configuration must already be present on the intended lab router. Never commit those files here.

After review, use the import script in the sibling builder checkout to refresh the tracked snapshot. Change the image version and qualify both outputs before accepting new hashes. A push here alone cannot publish an ISO. Build jobs have no credentials to read another repository.

These are experimental Edge 680 and Edge 3400 package sources, not a complete clone of the VyOS CLI. The deployment uses model-specific PCI locations, an identity check and dedicated QAT VFs. UIO does not provide VFIO DMA isolation. The managed LAN binds its feed during ACL application. Other interfaces and arbitrary chains remain outside this integration. Use isolated hardware only. OpenAI Codex assisted with implementation and testing.

R6 ships the [3400 WAN setting](edge/3400/wan.cli) as a VyOS configuration command. It applies only to the prepared three-queue eth5 profile with sufficient hugepages. Commit and save the command once, then confirm 8,192 RX descriptors per queue. A VPP restart can interrupt tunnels. Verify IPsec bindings and management afterwards. No persistent script reapplies or overrides the saved setting.

## R8 QAT profile

Requires the matching [driver and guard](https://github.com/mhannis/vyos-edge-build/tree/main/driver) in the R8 package. Both service profiles mount the test DPDK plugin inside the VPP service and check the raw API and guard at startup. The physical function stays on the Intel host driver. Keep unused VFs unbound and UIO access restricted. Do not apply these units independently of the image.
