# XTDB for the to-do app on Fly (todo.sdd, fly.xtdb.toml): the published standalone image, 2.2.1, pinned by digest as
# store/xtdb.sh pins it. It runs as root because Fly mounts the data volume owned by root.
FROM ghcr.io/xtdb/xtdb@sha256:9d16fd47d212872de8da490830a0943079c2cf415222af2585ac4d8019f8368c
USER root
