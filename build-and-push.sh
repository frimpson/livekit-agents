#!/bin/bash

# Build and push multi-platform Docker image to ECR
# Usage: ./build-and-push.sh [tag]

set -e

# Configuration
ECR_REPO="242201272267.dkr.ecr.ap-southeast-1.amazonaws.com/livekit-agents"
AWS_REGION="ap-southeast-1"
TAG=${1:-latest}

echo "Building multi-platform image for tag: $TAG"

# Login to ECR
echo "Logging in to ECR..."
aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $ECR_REPO

# Create and use a new builder instance for multi-platform builds
echo "Setting up Docker buildx for multi-platform builds..."
docker buildx create --name multiplatform-builder --use || true
docker buildx inspect --bootstrap

# Build and push multi-platform image
echo "Building and pushing multi-platform image..."
docker buildx build \
    --platform linux/amd64,linux/arm64 \
    --tag $ECR_REPO:$TAG \
    --push \
    .

echo "Successfully built and pushed multi-platform image: $ECR_REPO:$TAG"
echo "Supported platforms: linux/amd64, linux/arm64" 