#!/bin/sh
# Deploy with the scoped Cloudflare API token (Workers Scripts + leke.dev Workers Routes only),
# read from the macOS Keychain, instead of a broad `wrangler login` OAuth session.
# Store/rotate it with:  security add-generic-password -U -s cf-leke -a "$USER" -w
# In CI, set CLOUDFLARE_API_TOKEN as a secret instead.
set -e
if [ -z "$CLOUDFLARE_API_TOKEN" ]; then
  CLOUDFLARE_API_TOKEN=$(security find-generic-password -s cf-leke -w 2>/dev/null) || {
    echo "No CLOUDFLARE_API_TOKEN and no 'cf-leke' Keychain item. See comment in scripts/deploy.sh." >&2
    exit 1
  }
  export CLOUDFLARE_API_TOKEN
fi
exec npx wrangler deploy
