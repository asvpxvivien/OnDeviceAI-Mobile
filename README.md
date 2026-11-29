<div align="center">

<!-- Banner coming soon: <img src="assets/banner.svg" alt="On-Device AI for Mobile — Run AI directly on Android and iOS" width="100%"> -->

# 🧠 On-Device AI for Mobile

**A curated hub for running AI directly on the phone: Android, iOS and Flutter. Offline, private and fast.**

Curated resources, plus releases and news updated automatically.

[![Update news](https://github.com/asvpxvivien/OnDeviceAI-Mobile/actions/workflows/update-news.yml/badge.svg)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/actions/workflows/update-news.yml)
[![Last commit](https://img.shields.io/github/last-commit/asvpxvivien/OnDeviceAI-Mobile?label=last%20update)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/commits)
[![Stars](https://img.shields.io/github/stars/asvpxvivien/OnDeviceAI-Mobile?style=flat&logo=github)](https://github.com/asvpxvivien/OnDeviceAI-Mobile/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](#-contributing)

![Android](https://img.shields.io/badge/Android-34A853?style=for-the-badge&logo=android&logoColor=white)
![iOS](https://img.shields.io/badge/iOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![On-Device AI](https://img.shields.io/badge/On--Device%20AI-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)

</div>

---

## 📖 Table of Contents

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

## 💡 About

**On-Device AI for Mobile** is a public, continuously updated collection of resources for mobile developers who want to run AI **directly on the device** instead of calling a cloud API.

It covers:

- Platform AI features (Gemini Nano, ML Kit, Apple Foundation Models, Core ML)
- Inference runtimes (LiteRT, MediaPipe, ExecuTorch, ONNX Runtime, llama.cpp, MLX)
- Flutter packages for on-device ML and local LLMs
- Small models that fit on a phone
- Tutorials, samples and official documentation

The goal is simple: **help mobile developers ship AI features that work offline, respect privacy and cost nothing per request.**

## 🔒 Why On-Device AI?

| | ☁️ Cloud AI | 📱 On-Device AI |
| --- | --- | --- |
| **Privacy** | Data leaves the phone | Data stays on the phone |
| **Offline** | Needs a connection | Works anywhere |
| **Latency** | Network round trip | Instant, no network |
| **Cost** | Pay per request | Free after download |
| **Model size** | Very large models | Small, optimized models |

Most real apps combine both: on-device for fast, private, everyday tasks, and cloud for heavy reasoning.

## 🚀 Latest Updates

New releases of on-device AI runtimes and the latest articles, refreshed automatically.

<!-- NEWS-START -->
_Last automatic update: 29 November 2026 · [Browse the full archive →](news/README.md)_

### 🤖 Android

- [v2.1.6](https://github.com/google-ai-edge/LiteRT/releases/tag/v2.1.6) — LiteRT Releases · 29 Nov 2026
- [v0.20.0](https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0) — LiteRT-LM Releases · 23 Nov 2026
- [MediaPipe v1.2.3](https://github.com/google-ai-edge/mediapipe/releases/tag/v1.2.3) — MediaPipe Releases · 12 Nov 2026
- [1.0.23](https://github.com/google-ai-edge/gallery/releases/tag/1.0.23) — AI Edge Gallery Releases · 4 Nov 2026
- [Building an Offline Food Scanner on Android with Google AI Edge LiteRT and CameraX](https://dev.to/tusharahmed11/building-an-offline-food-scanner-on-android-with-google-ai-edge-litert-and-camerax-1gfc) — DEV #litert · 16 Nov 2026
- [Chrome Built-in AI and Gemini Nano: A Production Guide to the Prompt, Summarizer, and Rewriter APIs](https://dev.to/codingcatdev/chrome-built-in-ai-and-gemini-nano-a-production-guide-to-the-prompt-summarizer-and-rewriter-apis-342d) — DEV #gemininano · 31 Oct 2026

### 🍎 iOS & Apple

- [3.33.0](https://github.com/ml-explore/mlx-swift-lm/releases/tag/3.33.0) — MLX Swift LM Releases · 17 Nov 2026
- [1.4.0](https://github.com/huggingface/swift-transformers/releases/tag/1.4.0) — Swift Transformers Releases · 2 Nov 2026
- [How to Search 100+ iMessage Stickers & Reaction GIFs Offline (Without Scrolling)](https://dev.to/vaultbeat/how-to-search-100-imessage-stickers-reaction-gifs-offline-without-scrolling-3183) — DEV #coreml · 26 Nov 2026

### 💙 Flutter

- [Release v2.8.0](https://github.com/DenisovAV/flutter_edge_ai/releases/tag/v2.8.0) — flutter_gemma Releases · 28 Nov 2026

### 🌐 Cross-Platform Runtimes

- [v0.32.5](https://github.com/ml-explore/mlx/releases/tag/v0.32.5) — MLX Releases · 25 Nov 2026
- [v4.3.0](https://github.com/cactus-compute/cactus/releases/tag/v4.3.0) — Cactus Releases · 29 Nov 2026
- [Microsoft Aion Instruct Is the Free Windows AI Model — How to Run It Today](https://dev.to/shamuddin/microsoft-aion-instruct-is-the-free-windows-ai-model-how-to-run-it-today-4lbf) — DEV #ondeviceai · 29 Nov 2026
- [Stop Using One Prompt for Every Photo! Local Image Classification Before Calling Firebase AI Logic GenerativeModel](https://dev.to/gde/stop-using-one-prompt-for-every-photo-local-image-classification-before-calling-firebase-ai-logic-20gk) — DEV #mediapipe · 22 Nov 2026
- [v0.11.1](https://github.com/software-mansion/react-native-executorch/releases/tag/v0.11.1) — React Native ExecuTorch Releases · 19 Nov 2026
- [On-device LLMs in React Native (2026): Xybrid vs llama.rn vs React Native ExecuTorch](https://dev.to/xybrid/on-device-llms-in-react-native-2026-xybrid-vs-llamarn-vs-react-native-executorch-5612) — DEV #executorch · 14 Nov 2026

### 📘 Articles & Research

- [Introducing the llama.cpp benchmark dashboard for AMD Ryzen and Radeon](https://huggingface.co/blog/ggml-org/llamacpp-amd-bench) — Hugging Face Blog · 26 Nov 2026
- [ExecuTorch-TensorRT: PyTorch Robot Policies at NVIDIA TensorRT Speed](https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/) — PyTorch Blog · 24 Nov 2026
- [Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth](https://machinelearning.apple.com/research/depth-pro-2-monocular) — Apple Machine Learning Research · 20 Nov 2026
<!-- NEWS-END -->

## 📚 News Archive

Every collected release and article is kept in the [**news archive**](news/README.md), organized by month and category.

## 🧭 Where to Start

| I want to… | Android | iOS | Flutter |
| --- | --- | --- | --- |
| Read text, scan barcodes, detect faces | ML Kit | Vision framework | `google_mlkit_*` packages |
| Run a custom vision or audio model | LiteRT, MediaPipe | Core ML | `tflite_flutter` |
| Use a built-in system LLM | Gemini Nano | Foundation Models | Platform channels |
| Run an open LLM locally (Gemma, Llama…) | MediaPipe LLM Inference, llama.cpp | MLX Swift, llama.cpp | `flutter_gemma` |

## 🤖 Android

- [Gemini Nano](https://developer.android.com/ai/gemini-nano): Google's on-device model built into Android
- [ML Kit](https://developers.google.com/ml-kit): ready-to-use on-device APIs (text, barcodes, faces, translation)
- [LiteRT](https://ai.google.dev/edge/litert): Google's on-device runtime, formerly TensorFlow Lite
- [MediaPipe Solutions](https://ai.google.dev/edge/mediapipe/solutions/guide): cross-platform ML tasks, including LLM inference
- [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery): official app to try on-device models on your phone

## 🍎 iOS & Apple Platforms

- [Apple Machine Learning](https://developer.apple.com/machine-learning/): Apple's hub for ML on its platforms
- [Foundation Models](https://developer.apple.com/documentation/foundationmodels): Apple's on-device LLM framework
- [Core ML](https://developer.apple.com/documentation/coreml): run machine learning models in iOS apps
- [Create ML](https://developer.apple.com/machine-learning/create-ml/): train custom models on your Mac
- [Core ML Tools](https://github.com/apple/coremltools): convert PyTorch and other models to Core ML
- [MLX Swift](https://github.com/ml-explore/mlx-swift): Apple's array framework for ML in Swift

## 💙 Flutter Packages

- [google_mlkit_text_recognition](https://pub.dev/packages/google_mlkit_text_recognition): ML Kit text recognition (see the other `google_mlkit_*` packages)
- [tflite_flutter](https://pub.dev/packages/tflite_flutter): run LiteRT / TensorFlow Lite models
- [flutter_gemma](https://pub.dev/packages/flutter_gemma): run Gemma and other open LLMs on device
- [onnxruntime](https://pub.dev/packages/onnxruntime): ONNX Runtime bindings for Flutter
- [Google ML Kit Flutter](https://github.com/flutter-ml/google_ml_kit_flutter): the plugin family behind the `google_mlkit_*` packages

## 🌐 Cross-Platform Runtimes

- [llama.cpp](https://github.com/ggml-org/llama.cpp): run open LLMs on almost any device
- [ExecuTorch](https://github.com/pytorch/executorch): PyTorch's on-device inference runtime
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/): run ONNX models on Android and iOS
- [MLC LLM](https://github.com/mlc-ai/mlc-llm): compile and deploy LLMs natively on phones
- [MLX](https://github.com/ml-explore/mlx): Apple's open-source ML framework for Apple silicon

## 🧩 Models for Mobile

- [Gemma](https://ai.google.dev/gemma): Google's open models, including small on-device variants
- [Hugging Face Models](https://huggingface.co/models): filter by size and format (GGUF, LiteRT, Core ML, ONNX)
- [Kaggle Models](https://www.kaggle.com/models): ready-to-use models, many in LiteRT format

## 📘 Learning Resources

- [Google AI Edge](https://ai.google.dev/edge): official docs for on-device AI on Android, iOS and web
- [Android AI](https://developer.android.com/ai): Google's guide to AI features on Android
- [Apple Machine Learning Research](https://machinelearning.apple.com/): research and articles from Apple

## 🤝 Contributing

Contributions are welcome! If you know a useful tool, package, model or tutorial for on-device AI, open an issue or submit a pull request.

**To suggest a new source**, add an entry to [`sources/feeds.json`](sources/feeds.json):

```json
{ "name": "Source Name", "url": "https://example.com/feed.xml", "category": "Android", "type": "community", "enabled": true }
```

Please make sure the resource:

- Runs AI **on the device** (or clearly supports a hybrid on-device/cloud setup)
- Is high quality and comes from a reliable source
- Is free or has a clear free tier
- Is actively maintained

> Please do not edit the content between the `NEWS-START` and `NEWS-END` markers: it is generated automatically.

## 🔗 Related Projects

- [**MobileDevWeekly**](https://github.com/asvpxvivien/MobileDevWeekly-): a curated news hub for mobile developers (Flutter, Dart, Android, iOS, AI).
- [**AI Release Radar**](https://github.com/asvpxvivien/AIReleaseRadar): every new release of the AI tools developers use.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

<div align="center">

⭐ If this hub helps you ship AI on mobile, consider giving it a star!

</div>
