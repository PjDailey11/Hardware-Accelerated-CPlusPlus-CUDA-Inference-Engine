# High-Frequency CUDA Inference Engine

##Project Goal

This project demonstrates GPU inferencing by using a prediction model to evaluate market data and complete trades with sub-15 microsecond latency

## Architecture

1. **Model Export** - ResNet18 is exported to ONNX format using PyTorch's ONNX exporter
2. **TensorRT Optimization** - ONNX model is loaded into TensorRT, quantized to INT8, and compiled into an optimized GPU engine
3. **GPU Inference** - Synthetic market data is fed to the engine, inference runs on GPU, latency is measured rdtsc
