#!/bin/bash
# Deploy script for the blog

set -e

SERVER_USER="root"
SERVER_HOST="111.230.60.71"
SERVER_PORT="22"
DEPLOY_PATH="/opt/blog"

echo "=== Building Docker images ==="
docker-compose build

echo "=== Saving images ==="
docker save $(docker-compose images -q) > images.tar

echo "=== Uploading to server ==="
scp -P $SERVER_PORT images.tar docker-compose.yml backend frontend $SERVER_USER@$SERVER_HOST:$DEPLOY_PATH

echo "=== Deploying on server ==="
ssh -p $SERVER_PORT $SERVER_USER@$SERVER_HOST << EOF
    cd $DEPLOY_PATH
    docker-compose down || true
    docker load < images.tar
    docker-compose up -d
    docker rmi \$(docker images -f dangling=true -q) || true
    rm images.tar
EOF

echo "=== Cleanup local ==="
rm images.tar

echo "=== Deploy completed ==="
echo "Frontend: http://111.230.60.71"
echo "Backend API: http://111.230.60.71:8000"
