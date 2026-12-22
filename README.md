# Edge configuration integration

This private companion to [vyos-build](https://github.com/mhannis/vyos-build) owns the Edge profiles, systemd drop-ins, and native Go feed client and tests. The official vyos-1x package comes from the signed ISO. Its pinned version is 999.0-15619-g91f53e9df. No stock CLI files are replaced. The optional upstream remote is https://github.com/vyos/vyos-1x.

The 680 and 3400 directories select QAT, receive placement, outbound worker and IPv4 MSS settings. The identity, role, local accepted and candidate lists, and configuration must already be present on the intended lab router. Never commit those files here.

After review, use the import script in the sibling builder checkout to refresh the tracked snapshot. Change the image version and qualify both outputs before accepting new hashes. A push here alone cannot publish an ISO. Build jobs have no credentials to read another repository.
