# DiskImage architecture filtering

Cover architecture membership filtering through the deployed Fulfillment
public DiskImage API. For isolated fixture IDs, prove an AMD64 image matches
its own architecture and produces an empty result for ARM64. Prove a single
ARM64-or-S390X query over the three fixture IDs returns exactly the ARM64 and
S390X IDs. Keep existing lifecycle coverage. This is a test-only task in the
Fulfillment service-only integration phase.
