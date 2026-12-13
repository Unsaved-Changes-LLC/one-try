# Deployment - ONE TRY

## What this repository is

A Python package generated from this seed's own `blueprint.db_schema`. The domain model in
`one_try/models.py` and the tenant-scoped store in `one_try/store.py` are real and tested.
The business logic described in the seed's blueprint is specified, not implemented.

## Requirements

- Python 3.10 or newer (CI proves 3.10, 3.11 and 3.12)
- No external services. The store is in-process.

## Local run

```bash
python -m pip install -e .
python -m pytest -q
```

## Container

```bash
docker build -t one-try:local .
docker run --rm one-try:local
```

The default command runs the test suite inside the image. A deployment that cannot run its own
tests is not verified.

## Verification, not the deploy command

A build exiting zero proves the image built. It does not prove the package works. Confirm:

```bash
docker run --rm one-try:local python -c "import one_try; print('ok')"
```

## What is NOT implemented

- Persistence beyond the in-process store.
- Authentication and authorization.
- Any network interface. There is no HTTP server in this image by design.
