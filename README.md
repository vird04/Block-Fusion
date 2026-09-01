# BlockFusion

BlockFusion is an offline block-placement puzzle game built with **Kotlin Multiplatform** and **Compose Multiplatform**.

It is inspired by classic block-placement mechanics, featuring score tracking, local persistence, haptic feedback, and visual customization via skins.

## Features

- **Multiplatform**: Supports Android and iOS with shared logic and UI.
- **Gameplay**: 8x8 board, row and column clearing, and progressive difficulty.
- **Persistence**: High score and current game state saved locally.
- **Customization**: Multiple visual skins and high-contrast mode.
- **Haptic Feedback**: Tactile response for game actions.
- **Record Celebration**: Visual notification when beating your high score.

## Project Structure

- `composeApp/` — Shared code (`commonMain`) and platform-specific entry points (`androidMain`, `iosMain`).
- `iosApp/` — Xcode project shell for iOS.
- `gradle/` — Gradle wrapper and version catalog.
- `metadata/` — F-Droid compatible metadata.
- `LICENSE` — Apache License 2.0.

## Development

### Requirements
- Android Studio Ladybug or newer.
- JDK 17+.
- Android SDK 35.
- macOS with Xcode (for iOS builds and testing).

### Build Instructions

#### Android APK (Unsigned)
To generate an unsigned release APK for testing or F-Droid submission:

```bash
./gradlew :composeApp:assembleRelease
```

The APK will be located in `composeApp/build/outputs/apk/release/`.

#### iOS Compilation (Verification)
If you have a macOS environment:
```bash
./gradlew :composeApp:linkReleaseFrameworkIosArm64
```

## F-Droid Submission
This project includes a `metadata/com.blockfusion.yml` file compatible with F-Droid's build system. The build process is configured to be reproducible and does not require local signing keys for the release target.

## CI/CD
The project includes a GitHub Actions workflow (`.github/workflows/ios_build.yml`) that automatically verifies the iOS build and packages the framework on every push to the `main` branch.

## License
Licensed under the **Apache License, Version 2.0**. See the [LICENSE](LICENSE) file for details.
