<div align="center">

<img src="assets/banner.svg" alt="On-Device AI for Mobile — Run AI directly on the phone: Android, iOS and Flutter" width="100%">

# On-Device AI for Mobile

**A curated hub for running AI directly on the phone: Android, iOS and Flutter. Offline, private and fast.**

Curated resources, plus the latest releases and news, updated every day.

[![Update news](https://github.com/asvpxvivien/OnDeviceAI-Mobile/actions/workflows/update-news.yml/badge.svg)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/actions/workflows/update-news.yml)
[![Last commit](https://img.shields.io/github/last-commit/asvpxvivien/OnDeviceAI-Mobile?label=last%20update)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/commits)
[![Stars](https://img.shields.io/github/stars/asvpxvivien/OnDeviceAI-Mobile?style=flat&logo=github)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](#contributing)

![Android](https://img.shields.io/badge/Android-34A853?style=for-the-badge&logo=android&logoColor=white)
![iOS](https://img.shields.io/badge/iOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![On-Device AI](https://img.shields.io/badge/On--Device%20AI-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)

</div>

---

## Table of Contents

- [About](#-about)
- [Why On-Device AI?](#-why-on-device-ai)
- [Latest Updates](#-latest-updates)
- [News Archive](#-news-archive)
- [Where to Start](#-where-to-start)
- [Android](#-android)
- [iOS & Apple Platforms](#-ios--apple-platforms)
- [Flutter Packages](#-flutter-packages)
- [Cross-Platform Runtimes](#-cross-platform-runtimes)
- [Models for Mobile](#-models-for-mobile)
- [Learning Resources](#-learning-resources)
- [Contributing](#-contributing)
- [Related Projects](#-related-projects)
- [License](#-license)

## About

**On-Device AI for Mobile** is a public, continuously updated collection of resources for mobile developers who want to run AI **directly on the device** instead of calling a cloud API.

It covers:

- Platform AI features (Gemini Nano, ML Kit, Apple Foundation Models, Core ML)
- Inference runtimes (LiteRT, MediaPipe, ExecuTorch, ONNX Runtime, llama.cpp, MLX)
- Flutter packages for on-device ML and local LLMs
- Small models that fit on a phone
- Tutorials, samples and official documentation

The goal is simple: **help mobile developers ship AI features that work offline, respect privacy and cost nothing per request.**

## Why On-Device AI?

| | Cloud AI | On-Device AI |
| --- | --- | --- |
| **Privacy** | Data leaves the phone | Data stays on the phone |
| **Offline** | Needs a connection | Works anywhere |
| **Latency** | Network round trip | Instant, no network |
| **Cost** | Pay per request | Free after download |
| **Model size** | Very large models | Small, optimized models |

Most real apps combine both: on-device for fast, private, everyday tasks, and cloud for heavy reasoning.

## Latest Updates

The freshest releases of on-device AI runtimes and the latest articles from official blogs and the community.

<!-- NEWS-START -->
_Last automatic update: 9 December 2026 · [Browse the full archive →](news/README.md)_

### Android

- [v0.20.2: Merge pull request #5006 from google-ai-edge/fix-v0.20.1-metal-buffers](https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.2) — LiteRT-LM Releases · 9 Dec 2026
- [1.0.24](https://github.com/google-ai-edge/gallery/releases/tag/1.0.24) — AI Edge Gallery Releases · 8 Dec 2026
- [Fast, trusted calibrated on-device decisions with the new ML Kit Decisions API](https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api) — Android Developers Blog · 8 Dec 2026
- [LiteRT Quantizer 0.12.0](https://github.com/google-ai-edge/LiteRT/releases/tag/litert-quantizer-v0.12.0) — LiteRT Releases · 4 Dec 2026
- [Offline by Default: Shipping Gemini Nano Features Without a Server](https://dev.to/sivavishnu_r_1ee8971ed42d/offline-by-default-shipping-gemini-nano-features-without-a-server-4di4) — DEV #gemininano · 1 Dec 2026
- [Building an Offline Food Scanner on Android with Google AI Edge LiteRT and CameraX](https://dev.to/tusharahmed11/building-an-offline-food-scanner-on-android-with-google-ai-edge-litert-and-camerax-1gfc) — DEV #litert · 16 Nov 2026

### iOS & Apple

- [0.33.1](https://github.com/ml-explore/mlx-swift/releases/tag/0.33.1) — MLX Swift Releases · 7 Dec 2026
- [3.33.0](https://github.com/ml-explore/mlx-swift-lm/releases/tag/3.33.0) — MLX Swift LM Releases · 17 Nov 2026
- [Running Real-ESRGAN in Core ML on big images: tiles, seams, memory and ANE vs GPU](https://dev.to/kayabyte/running-real-esrgan-in-core-ml-on-big-images-tiles-seams-memory-and-ane-vs-gpu-414d) — DEV #coreml · 5 Dec 2026

### Flutter

- [Face recognition in a Flutter or React Native app: on-device SDK or cloud API?](https://dev.to/sightradar/face-recognition-in-a-flutter-or-react-native-app-on-device-sdk-or-cloud-api-5gk7) — DEV #flutter (on-device AI) · 9 Dec 2026
- [native-v0.21.0-dev.20261205-a](https://github.com/DenisovAV/flutter_edge_ai/releases/tag/native-v0.21.0-dev.20261205-a) — flutter_gemma Releases · 7 Dec 2026

### Cross-Platform Runtimes

- [v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5) — MLX Releases · 25 Nov 2026
- [How to measure head height and eye line in a passport photo with MediaPipe](https://dev.to/mohd_saqib_11828b5d0d349a/how-to-measure-head-height-and-eye-line-in-a-passport-photo-with-mediapipe-cb7) — DEV #mediapipe · 7 Dec 2026
- [Phân tích Cohere Transcribe 2 và bản Nano 450M: Khi ASR mã nguồn mở vượt mặt ElevenLabs Scribe v3 ngay trên thiết bị biên](https://dev.to/tintucai/phan-tich-cohere-transcribe-2-va-ban-nano-450m-khi-asr-ma-nguon-mo-vuot-mat-elevenlabs-scribe-v3-26oo) — DEV #ondeviceai · 7 Dec 2026
- [v1.0.0](https://github.com/software-mansion/react-native-executorch/releases/tag/v1.0.0) — React Native ExecuTorch Releases · 7 Dec 2026
- [v4.3.1](https://github.com/cactus-compute/cactus/releases/tag/v4.3.1) — Cactus Releases · 29 Nov 2026
- [On-device LLMs in React Native (2026): Xybrid vs llama.rn vs React Native ExecuTorch](https://dev.to/xybrid/on-device-llms-in-react-native-2026-xybrid-vs-llamarn-vs-react-native-executorch-5612) — DEV #executorch · 14 Nov 2026

### Articles & Research

- [Rubrics as Privileged Information for Open-Ended Generation](https://machinelearning.apple.com/research/rubrics-privileged-information) — Apple Machine Learning Research · 7 Dec 2026
- [Welcome Qwen 4: Cutting-edge intelligence on-device](https://huggingface.co/blog/qwen4) — Hugging Face Blog · 4 Dec 2026
- [From Models to Moments: What Developers Built During ExecuTorch Hackathon](https://pytorch.org/blog/from-models-to-moments-what-developers-built-during-executorch-hackathon/) — PyTorch Blog · 3 Dec 2026
<!-- NEWS-END -->

## News Archive

Every collected release and article is kept in the [**news archive**](news/README.md), organized by month and category. Nothing gets lost when the list above is refreshed.

## Where to Start

| I want to… | Android | iOS | Flutter |
| --- | --- | --- | --- |
| Read text, scan barcodes, detect faces | ML Kit | Vision framework | `google_mlkit_*` packages |
| Run a custom vision or audio model | LiteRT, MediaPipe | Core ML | `tflite_flutter` |
| Use a built-in system LLM | Gemini Nano | Foundation Models | Platform channels |
| Run an open LLM locally (Gemma, Llama…) | MediaPipe LLM Inference, llama.cpp | MLX Swift, llama.cpp | `flutter_gemma` |

## Android

- [Gemini Nano](https://developer.android.com/ai/gemini-nano) — Google's on-device model built into Android
- [ML Kit](https://developers.google.com/ml-kit) — ready-to-use on-device APIs (text, barcodes, faces, translation)
- [LiteRT](https://ai.google.dev/edge/litert) — Google's on-device runtime, formerly TensorFlow Lite
- [MediaPipe Solutions](https://ai.google.dev/edge/mediapipe/solutions/guide) — cross-platform ML tasks, including LLM inference
- [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) — official app to try on-device models on your phone

## iOS & Apple Platforms

- [Apple Machine Learning](https://developer.apple.com/machine-learning/) — Apple's hub for ML on its platforms
- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) — Apple's on-device LLM framework
- [Core ML](https://developer.apple.com/documentation/coreml) — run machine learning models in iOS apps
- [Create ML](https://developer.apple.com/machine-learning/create-ml/) — train custom models on your Mac
- [Core ML Tools](https://github.com/apple/coremltools) — convert PyTorch and other models to Core ML
- [MLX Swift](https://github.com/ml-explore/mlx-swift) — Apple's array framework for ML in Swift

## Flutter Packages

- [google_mlkit_text_recognition](https://pub.dev/packages/google_mlkit_text_recognition) — ML Kit text recognition (see the other `google_mlkit_*` packages)
- [tflite_flutter](https://pub.dev/packages/tflite_flutter) — run LiteRT / TensorFlow Lite models
- [flutter_gemma](https://pub.dev/packages/flutter_gemma) — run Gemma and other open LLMs on device
- [onnxruntime](https://pub.dev/packages/onnxruntime) — ONNX Runtime bindings for Flutter
- [Google ML Kit Flutter](https://github.com/flutter-ml/google_ml_kit_flutter) — the plugin family behind the `google_mlkit_*` packages

## Cross-Platform Runtimes

- [llama.cpp](https://github.com/ggml-org/llama.cpp) — run open LLMs on almost any device
- [ExecuTorch](https://github.com/pytorch/executorch) — PyTorch's on-device inference runtime
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/) — run ONNX models on Android and iOS
- [MLC LLM](https://github.com/mlc-ai/mlc-llm) — compile and deploy LLMs natively on phones
- [MLX](https://github.com/ml-explore/mlx) — Apple's open-source ML framework for Apple silicon

## Models for Mobile

- [Gemma](https://ai.google.dev/gemma) — Google's open models, including small on-device variants
- [Hugging Face Models](https://huggingface.co/models) — filter by size and format (GGUF, LiteRT, Core ML, ONNX)
- [Kaggle Models](https://www.kaggle.com/models) — ready-to-use models, many in LiteRT format

## Learning Resources

- [Google AI Edge](https://ai.google.dev/edge) — official docs for on-device AI on Android, iOS and web
- [Android AI](https://developer.android.com/ai) — Google's guide to AI features on Android
- [Apple Machine Learning Research](https://machinelearning.apple.com/) — research and articles from Apple

## Contributing

Contributions are welcome! If you know a useful tool, package, model, tutorial or news source for on-device AI, feel free to open an issue or submit a pull request.

Please make sure the resource is:

- Running AI **on the device** (or clearly supporting a hybrid on-device/cloud setup)
- High quality and from a reliable source
- Free or with a clear free tier
- Safe and actively maintained

## Related Projects

- [**MobileDevWeekly**](https://github.com/asvpxvivien/MobileDevWeekly-) — a curated news hub for mobile developers (Flutter, Dart, Android, iOS, AI).
- [**AI Release Radar**](https://github.com/asvpxvivien/AIReleaseRadar) — every new release of the AI tools developers use.

## License

This project is licensed under the [MIT License](LICENSE).

<div align="center">

If this hub helps you ship AI on mobile, consider giving it a star!

</div>
