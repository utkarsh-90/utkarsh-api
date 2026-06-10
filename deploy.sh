#!/usr/bin/env bash
set -euo pipefail

# Run after: gigalixir login
# Usage: DATABASE_URL="postgresql://..." ./deploy.sh

if ! gigalixir account &>/dev/null; then
  echo "Not logged in. Run: gigalixir login"
  exit 1
fi

if [[ -z "${DATABASE_URL:-}" ]]; then
  echo "Set DATABASE_URL from Neon console (utkarsh-site → Connect), then re-run."
  exit 1
fi

APP_NAME="${APP_NAME:-utkarsh-api}"

if ! gigalixir apps:info -a "$APP_NAME" &>/dev/null; then
  echo "Creating Gigalixir app: $APP_NAME"
  gigalixir apps:create -n "$APP_NAME"
fi

gigalixir git:remote -a "$APP_NAME" 2>/dev/null || true

SECRET_KEY="$(python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
FRONTEND_URL="${FRONTEND_URL:-https://utkarsh-frontend.vercel.app}"

gigalixir config:set -a "$APP_NAME" \
  SECRET_KEY="$SECRET_KEY" \
  DEBUG=False \
  ALLOWED_HOSTS="${APP_NAME}.gigalixirapp.com" \
  DATABASE_URL="$DATABASE_URL" \
  FRONTEND_URL="$FRONTEND_URL" \
  CORS_ALLOWED_ORIGINS="$FRONTEND_URL"

echo "Deploying to https://${APP_NAME}.gigalixirapp.com ..."
git push gigalixir main

echo ""
echo "Done. Create admin user:"
echo "  gigalixir ps:run -a $APP_NAME python manage.py createsuperuser"
echo ""
echo "Then set Vercel env:"
echo "  cd ../frontend"
echo "  npx vercel env add NEXT_PUBLIC_API_URL production"
echo "  # value: https://${APP_NAME}.gigalixirapp.com"
echo "  npx vercel --prod"
