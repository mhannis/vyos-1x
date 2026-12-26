# Installed VyOS overlay shutdown

OpenAI Codex assisted with implementation and testing on Edge 680 and Edge
3400 lab systems. This is an opt-in image component for the tested Debian 12
based VyOS image with systemd 252, one ext4 persistence disk, a single
loop-mounted SquashFS and a writable overlay under the image's boot folder.
The matching builder installs these files with the modes in stage.py.
The loader paths and hook location are specific to this amd64 build.

The persistence filesystem supplies both the root overlay upper directory
and the file used by the loop device. Attempting to unmount it before
releasing the active root results in EBUSY.

* The generator checks the active overlay and its backing mount, skips
  nonpersistent boots, and removes default unmount ordering for only that
  backing mount. Ordinary filesystems keep their dependencies.
* The boot service builds a private 32 MiB maximum tmpfs under
  /run/initramfs. The parent stays noexec. It copies the distribution's
  shutdown manager, BusyBox and their loader dependencies, resolves them in
  the new root, and publishes the executable last. It refuses an occupied
  directory. Preparation errors fail the unit and leave standard shutdown
  available. Investigate any failed unit before relying on the pivot.
* On shutdown, systemd pivots into RAM. The small shell entry moves the
  backing mount out of the old root hierarchy and hands the original
  arguments to systemd-shutdown. This lets the normal manager release the
  old root, loop device and SSD and perform its normal sync and power action.
* A second-stage hook checks the mount table, loop backing file and ext4
  registration. A passing boot requires a positive serial confirmation and
  no unmount, loop or finalization errors. Missing evidence is inconclusive.

Use the [systemd initrd interface](https://systemd.io/INITRD_INTERFACE/).
Validate reboot and poweroff on disposable installed-layout guests, including
an offline read-only filesystem check. Booting a live ISO alone cannot
exercise the installed path. On hardware verify the service and mount
options, serial shutdown record and next boot journal. Keep a previous
image available. RAID, encrypted disks, additional loop devices and other
initrd implementations have not been qualified.
