#!/bin/bash

# Function to check and install a package
install_dependency() {
    local package_name=$1
    if ! python3 -c "import ${package_name}" &> /dev/null; then
        echo "Installing dependency: ${package_name}"
        pip install "${package_name}"
    else
        echo "Dependency ${package_name} is already installed."
    fi
}

# Check and install required dependencies
install_dependency requests
install_dependency urllib3

pip install urllib3==1.26.16

echo "All dependencies are installed."
