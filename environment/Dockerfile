# Base image: python:3.12-slim-bookworm — a Docker Official Image
# (docker.io/library/python, built on debian:bookworm-slim), pinned by @sha256
# digest for a reproducible build. Do not use a mutable tag such as
# python:latest (the original), which is not reproducible.
FROM python:3.12-slim-bookworm@sha256:8a7e7cc04fd3e2bd787f7f24e22d5d119aa590d429b50c95dfe12b3abe52f48b

# pytest + the CTRF reporter are baked in at build time so the verifier can
# run fully offline (the task grades with allow_internet = false).
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Build context contents copied into the agent image:
#   - access.log  : the task input (required)
# Removed from the build context (NOT present and NOT copied):
#   - solution_hint.py : the reference solution, which previously leaked into
#     the agent image via `COPY solution_hint.py /app/`. Deleted from
#     environment/ so it cannot be shipped to the agent.
COPY access.log /app/access.log
