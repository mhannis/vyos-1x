# R16 saved settings

Use [680.cli](680.cli) on either 680 as a reference. The [3400.cli](3400.cli) excerpt is specific to the hub. Both excerpts contain only the ten saved CPU, memory and VPP tuning commands per model. Do not execute them as a deployment script. Confirm console access, port mapping, current configuration and image compatibility first.

| Router | Saved overrides | Generated or native behavior |
|---|---|---|
| 680 A and B | CPUs 8-15 isolated, 4 GiB hugepages, 5 VPP threads, eth4 and eth5 each 4 RX queues | Main 8, workers 9-12. WAN RX and inbound SA on worker 2. LAN RX and outbound SA on worker 0. Five TX queues per port. |
| 3400 | CPUs 4-7 isolated, 6 GiB hugepages, 4 VPP threads, eth5 and eth6 each 3 RX queues | Main 4, workers 5-7. WAN RX workers 0/1/2, LAN 2/1/2. Local peer rules select queues. Four TX queues per port. |

Both profiles explicitly set WAN RX and TX to 8192 and LAN RX to 4096. LAN TX was 1024 by default. The main loop gets a dedicated TX queue. More LAN RX slots cleared the measured 680 misses. The deeper 3400 option increased worst-case RTT. Check regenerated defaults after upgrades.

The local R16 package handles accelerator readiness, SA ownership, MSS and feed refresh. A stock image with these lines alone will not implement that behavior. Keep protected steering inputs and site policy private. The unsupported NIC override and UIO binding require separate risk review. Kernel changes require a reboot.

See the [R16 tuning guide](https://github.com/mhannis/vyos-edge-build/blob/main/TUNING.md) for verification, latency comparisons and performance on all three devices. These documentation files do not update the packaged release or trigger deployment.
