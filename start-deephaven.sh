#!/bin/bash

# Deephaven Community Core Startup Script
# This script starts Deephaven with proper Java configuration and authentication

echo "Starting Deephaven Community Core..."
echo "Java version:"
/opt/homebrew/opt/openjdk@17/bin/java -version

echo -e "\nStarting Deephaven server..."
echo "Access the web IDE at: http://localhost:10000/ide"
echo "Use password: YOUR_SECURE_PASSWORD_HERE"
echo -e "\nPress Ctrl+C to stop the server\n"

# Start Deephaven with Java 17 and authentication
JAVA_HOME="/opt/homebrew/opt/openjdk@17" \
PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH" \
deephaven server --jvm-args "-Xmx4g -Dauthentication.psk=YOUR_SECURE_PASSWORD_HERE"