#!/bin/bash

# Build and push single-platform Docker image to ECR
# Usage: ./build-single-platform.sh [platform] [tag]
# Platform options: amd64, arm64

set -e

# Configuration
ECR_REPO="242201272267.dkr.ecr.ap-southeast-1.amazonaws.com/livekit-agents"
AWS_REGION="ap-southeast-1"
PLATFORM=${1:-amd64}
TAG=${2:-latest}

echo "Building $PLATFORM platform image for tag: $TAG"

# Login to ECR
echo "Logging in to ECR..."
aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $ECR_REPO

# Build for specific platform
echo "Building image for platform: linux/$PLATFORM"
docker build \
    --platform linux/$PLATFORM \
    --tag $ECR_REPO:$TAG \
    .

# Push to ECR
echo "Pushing image to ECR..."
docker push $ECR_REPO:$TAG

echo "Successfully built and pushed image: $ECR_REPO:$TAG (linux/$PLATFORM)" 