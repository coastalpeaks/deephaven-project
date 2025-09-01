# Docker Installation for Deephaven

## Issue Diagnosis

The pip-based Deephaven installation is having JVM initialization issues. The recommended solution is to use Docker.

## Install Docker Desktop

1. **Download Docker Desktop for macOS:**
   - Visit: https://docs.docker.com/desktop/install/mac-install/
   - Download the ARM64 version (for Apple Silicon Mac)
   - Or Intel version if you have an Intel Mac

2. **Install Docker Desktop:**
   - Open the downloaded .dmg file
   - Drag Docker to Applications
   - Launch Docker from Applications
   - Follow the setup wizard

## Once Docker is Installed

Run this command to start Deephaven:

```bash
docker run --rm --name deephaven -p 10000:10000 \
  -e "START_OPTS=-Dauthentication.psk=your_secure_password_here" \
  ghcr.io/deephaven/server:latest
```

Then access: http://localhost:10000/?psk=your_secure_password_here

## Alternative: Manual Setup

If Docker is not an option, the issue appears to be with JVM compiler directives hanging during startup. This is a known issue that typically requires:

1. Different JVM flags
2. Different Java version
3. Or Docker environment

## Current Status

- ✅ Java 17 installed
- ✅ Deephaven Python packages installed  
- ❌ JVM initialization hanging on compiler directives
- 🔄 Docker recommended as most reliable solution