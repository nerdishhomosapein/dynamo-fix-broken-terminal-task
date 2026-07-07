#!/bin/bash
# Runs the verifier and reports results the way Harbor expects:
#   - a CTRF JSON report at /logs/verifier/ctrf.json
#   - a reward (1 pass / 0 fail) at /logs/verifier/reward.txt
# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile), so this runs fully offline.

mkdir -p /logs/verifier

pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
