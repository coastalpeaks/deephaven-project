# Deephaven Community Core Setup

## ✅ Installation Complete

Your Deephaven setup is ready! Here's what was installed:

### Dependencies Installed:
- **Java OpenJDK 17** - `/opt/homebrew/opt/openjdk@17`
- **Deephaven Server** - via pip3 (latest version 0.39.8)
- **Python libraries** - pandas, numpy, pyarrow, ipywidgets

### Repository Cloned:
- **Location**: `/Users/jamesliu/deephaven-core`
- **Source**: https://github.com/deephaven/deephaven-core

## 🚀 Quick Start

### Option 1: Use the Startup Script (Recommended)
```bash
./start-deephaven.sh
```

### Option 2: Manual Start
```bash
export JAVA_HOME="/opt/homebrew/opt/openjdk@17"
export PATH="/opt/homebrew/opt/openjdk@17/bin:$PATH"
deephaven server --jvm-args "-Xmx4g -Dauthentication.psk=your_secure_password_here"
```

### Accessing Deephaven
1. Start the server using one of the methods above
2. Open browser to: http://localhost:10000/ide
3. Use password: `your_secure_password_here`

## 📚 Next Steps

1. **Change the password** in `start-deephaven.sh` from `your_secure_password_here` to something secure
2. **Explore the examples** in the web IDE
3. **Read the documentation**: https://deephaven.io/core/docs/
4. **Try the tutorials**: https://deephaven.io/core/docs/tutorials/

## 🐳 Docker Alternative (Optional)

If you prefer Docker, you can install Docker Desktop from https://docker.com and use:
```bash
docker run --rm --name deephaven -p 10000:10000 ghcr.io/deephaven/server:latest
```

## 🔧 Development

For development work with the cloned repository:
- Source code: `/Users/jamesliu/deephaven-core`
- Build system: Gradle
- Requires Java 11-22 (✅ OpenJDK 17 installed)

## 📋 System Info

- **OS**: macOS
- **Java**: OpenJDK 17.0.16
- **Python**: 3.13.5
- **Deephaven**: 0.39.8