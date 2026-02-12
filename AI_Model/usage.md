image → preprocess → CLIP → 512-d embedding → ONNX model → AI/Real

Option B — Run everything on mobile (hard)

You would need to port CLIP to ONNX and run it on mobile (huge, >300MB, slow).

Then feed embedding to classifier ONNX.

Not practical for real apps.

4️⃣ Recommended solution for your use case

Keep your existing ONNX model (clip_ai_detector.onnx) for the classifier.

Build a small Python server (FastAPI or Flask) that:

Receives the image uploaded by the user

Computes CLIP embedding

Feeds it into ONNX model

Returns AI probability / label

Mobile app (React Native or Flutter) just uploads the image and shows the result from API.

This is how apps like “Detect AI Image” work in practice.

import { InferenceSession, Tensor } from 'onnxruntime-react-native';

const session = await InferenceSession.create('clip_ai_detector.onnx');

// Example: 512-d float array from Python CLIP
const clip_features = new Float32Array(512);

// Create input tensor
const inputTensor = new Tensor('float32', clip_features, [1, 512]);

// Run inference
const outputMap = await session.run({ clip_features: inputTensor });
const score = outputMap.score.data[0];

// Convert to label
const label = score > 0.5 ? 'AI GENERATED' : 'REAL';
console.log({ score, label });

import 'package:onnxruntime_flutter/onnxruntime_flutter.dart';

final session = await InferenceSession.create('assets/clip_ai_detector.onnx');

final clipFeatures = Float32List(512); // Fill with your CLIP embedding
final input = Tensor.fromFloat32List(clipFeatures, shape: [1, 512]);

final output = await session.run({'clip_features': input});
final score = output['score']!.float32Value[0];

final label = score > 0.5 ? 'AI GENERATED' : 'REAL';
print({'score': score, 'label': label});
