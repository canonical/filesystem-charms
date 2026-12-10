"""Constants used within the charm."""

BASE_PACKAGES = ("ceph-common", "nfs-common", "autofs")
# TODO: switch to the signed Lustre kernel modules once they are published for 26.04.
LUSTRE_PACKAGES = (
    "lustre-dkms",
    "lustre-client-utils",
    "rdma-core",
)
