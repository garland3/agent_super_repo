FROM ubuntu:22.04

# Install basic dependencies and LLVM for better instrumentation
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential \
    wget \
    clang \
    llvm \
    llvm-dev \
    libtool \
    automake \
    python3 \
    python3-pip \
    git && \
    apt-get clean

# Clone and install AFL++
RUN git clone https://github.com/AFLplusplus/AFLplusplus.git /AFLplusplus && \
    cd /AFLplusplus && \
    make distrib && \
    make install

# Set PATH explicitly without including current directory
ENV PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/AFLplusplus"

# Configure core pattern for AFL++
RUN echo core | tee /proc/sys/kernel/core_pattern || true

# Set environment variable as fallback if core pattern can't be set
ENV AFL_I_DONT_CARE_ABOUT_MISSING_CRASHES=1

WORKDIR /app
