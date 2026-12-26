# VPP NAT44 shared external ports

The static mapping key now includes the protocol and numeric external port.
Two services can use the same IPv4 address and port if one uses TCP and the other
uses UDP. Each still needs its own rule. Duplicate protocol mappings and
address-only overlaps still fail validation. This change grants no firewall access.

* [Installed layout](installed.patch) targets the unmodified VyOS validator in a
  disposable image staging tree. Both Edge models use the same Python entry point.
* [Source layout and CLI regression](rolling.patch) targets vyos/vyos-1x
  revision 879ddc3b32f6bc39e50c897b29afe77f919a80dd.
  Apply one layout only. The CLI test exercises creation, invalid edits and
  removing the TCP mapping while retaining UDP.
* [Focused validator checks](../../tests/nat44_protocol.py) require a disposable
  VyOS guest with VPP running and two test interfaces named host-lan and host-wan.
  Run `python3 nat44_protocol.py /path/to/vpp_nat_nat44.py` against each version.

The original verify function failed three of twelve synthetic cases, covering
TCP then UDP, UDP then TCP, and two spellings of the same numeric port in a
direct configuration dictionary. The patched verifier passed all twelve.
The numeric spelling test does not assume that the CLI accepts leading zeroes.
On VPP 25.10, applying the pair forwarded TCP and UDP on port 8443 to port
9080. Deleting either protocol left its peer functional. These checks used
AF_PACKET and direct verify/apply calls. The upstream CLI suite is pending.

This candidate is outside the locked Edge snapshot. Existing ISOs are unchanged.
OpenAI Codex assisted with implementation and testing.
