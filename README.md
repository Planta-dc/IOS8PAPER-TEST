# IOS8PAPER-TEST

Paper Tracer Test — a generic image-tracing app for Android (built with React Native + Expo).

Turn your phone into a tracing lightbox: open an image, lock the screen, put paper on top, and draw.

## Structure

- `papertracertest/` — Expo React Native app (Android-focused)
- `.github/workflows/ci.yml` — CI workflow: lint, type-check, and Android APK build

## Features

- Pick images from Gallery or Camera
- Explore library of traceable drawings
- Pan, pinch-zoom, and rotate to fit your paper
- Lock canvas so touches won't shift the image while tracing
- Brightness control to dim screen for tracing through paper
- Contrast outline toggle
- Recentering button

## Android Build

The app uses Expo. To build a local APK:

```bash
cd papertracertest
npx expo run:android
```

Or via EAS Build (cloud):

```bash
cd papertracertest
npx eas build --platform android --profile preview
```

## CI

GitHub Actions runs on push/PR:
- TypeScript type-check
- ESLint
- Android APK build (on branch pushes)
