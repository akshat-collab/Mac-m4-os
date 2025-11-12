#!/bin/bash
# Build and deploy MacOS M4 Docker image

DOCKER_USER=${DOCKER_USER:-"yourusername"}
IMAGE_NAME="macos-m4"
VERSION=${1:-"latest"}

echo "🐳 Building Docker image..."

# Build the image
docker build -t $DOCKER_USER/$IMAGE_NAME:$VERSION .

if [ $? -eq 0 ]; then
    echo "✅ Build successful!"
    
    # Tag as latest if version specified
    if [ "$VERSION" != "latest" ]; then
        docker tag $DOCKER_USER/$IMAGE_NAME:$VERSION $DOCKER_USER/$IMAGE_NAME:latest
    fi
    
    echo ""
    echo "To run locally:"
    echo "  docker run -it $DOCKER_USER/$IMAGE_NAME:$VERSION"
    echo ""
    
    read -p "Push to Docker Hub? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "📤 Pushing to Docker Hub..."
        docker push $DOCKER_USER/$IMAGE_NAME:$VERSION
        if [ "$VERSION" != "latest" ]; then
            docker push $DOCKER_USER/$IMAGE_NAME:latest
        fi
        echo "✅ Pushed successfully!"
        echo ""
        echo "Others can now run:"
        echo "  docker pull $DOCKER_USER/$IMAGE_NAME"
        echo "  docker run -it $DOCKER_USER/$IMAGE_NAME"
    fi
else
    echo "❌ Build failed!"
    exit 1
fi

