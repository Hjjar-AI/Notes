# Android release automation reference

This markdown file serves as the comprehensive technical guide for your open-source Android project built with modern IDE toolchains (Android Studio Quail 4 / Rabbit 1) and fully automated using cloud-based CI/CD workflows.

🛠️ Open-Source Android Deployment & Automation Manual

This documentation establishes the structural choices, dependency baselines, and cloud-hosted continuous integration architectures optimized for direct, non-Play Store software distribution (such as via GitHub or F-Droid).

📌 1. IDE Toolchain Baselines

When evaluating the migration from Android Studio Quail 4 to Android Studio Rabbit 1, the primary adjustments impact performance pipelines, underlying compiler support, and automation compatibility.
       [ Quail 4 ]                      [ Rabbit 1 ]
   --------------------             --------------------
   • Gradle 8.x Baseline            • Gradle 9.8 Native
   • Java 17 Toolchains             • Java 21 Toolchains
   • Local Gemma 4 AI Chat          • Multi-tasking Agent Workflows

Direct Feature Comparison

• Android Gradle Plugin (AGP) Floors: Both environments fully support compilation down to an absolute baseline of API Level 24 (Android 7.0). This limitation is hard-coded into modern androidx Jetpack lifecycle components and Google Play Services binaries.
• Decoupled SDK Maintenance: Because this application is distributed independently as open-source software outside the Google Play ecosystem, it is exempt from mandatory targetSdk upgrades. You are free to freeze your target level according to your project's distinct development lifecycle.
• Legacy Preservation Target (Optional): If your application must target legacy Android versions below Android 7.0 (such as API 19 or API 21), you can achieve this within either IDE by explicitly stripping out modern Jetpack and Google Play Services dependencies, then managing custom bytecode desugaring.

🏗️ 2. Dynamic Build Configuration (build.gradle)

To ensure that the automated release artifacts capture changes accurately, the build pipeline is configured to automatically inject the application version name directly into the compiled binary output name.
Update your application-level build configuration using one of the following variations depending on your project language architecture:

Option A: Kotlin DSL (app/build.gradle.kts)

kotlin
android {
    defaultConfig {
        applicationId = "com.example.myapp"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0" // Extracted dynamically for file naming
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            
            // Injects version semantics straight into the generated APK file name
            applicationVariants.all {
                val variant = this
                variant.outputs.all {
                    val output = this as com.android.build.gradle.internal.api.BaseVariantOutputImpl
                    output.outputFileName = "myapp-v${variant.versionName}.apk"
                }
            }
        }
    }
}
Use code with caution.

Option B: Groovy DSL (app/build.gradle)

groovy
android {
    defaultConfig {
        applicationId "com.example.myapp"
        minSdk 24
        targetSdk 35
        versionCode 1
        versionName "1.0.0"
    }

    buildTypes {
        release {
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'

            // Injects version semantics straight into the generated APK file name
            applicationVariants.all { variant ->
                variant.outputs.all { output ->
                    outputFileName = "myapp-v${variant.versionName}.txt"
                }
            }
        }
    }
}
Use code with caution.

🔒 3. Secret Environment Storage Setup

Automating code signing inside a shared, public repository requires isolating cryptographic identities from the main codebase. Never check a raw keystore file directly into source control.

Cryptographic Serialization Steps

1. Locate your localized production signature keystore (.jks or .keystore).
2. Execute the following terminal instruction to transform the binary into an encrypted, portable Base64 text string:
	• Linux / macOS System Terminal:bash
base64 -i my-release-key.jks -o keystore_base64.txt
Use code with caution.
	• Windows Environment PowerShell:powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("my-release-key.jks")) > keystore_base64.txt
Use code with caution.
3. Copy the entire generated string value inside keystore_base64.txt.

GitHub Secrets Integration

In your project repository, go to Settings > Secrets and variables > Actions, click New repository secret, and establish these exact definitions:

Secret Environment Variable	Required Payload Value
SIGNING_KEY	Paste the exact Base64 string from your keystore_base64.txt asset.
KEY_STORE_PASSWORD	The primary master key passphrase governing your target keystore container.
ALIAS	The specific logical identifier assigned to your active encryption key certificate.
KEY_PASSWORD	The dedicated, specific passphrase matching your declared key certificate alias.


🚀 4. Automated CI/CD Pipeline (android.yml)

Save this structural logic declaration exactly under the file path .github/workflows/android.yml in your repository.
This workflow features an Android Studio Rabbit 1 optimized build profile (JDK 21), automatically decodes and injects code-signing identities on the fly, and outputs signed APKs. Furthermore, it includes conditional step triggers to parse software tags and auto-attach compiled binaries straight to a secure GitHub Release Draft.
yaml
name: Android CI & Release

on:
  push:
    branches: [ "main" ]
    tags:
      - 'v*' # Fires the release engine automatically when tagging formats like v1.2.4 occur
  pull_request:
    branches: [ "main" ]

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: write # Essential permission parameter to authorize Release Draft generation

    steps:
    - name: Checkout Repository Source
      uses: actions/checkout@v4

    - name: Initialize JDK 21 Toolchain Runtime
      uses: actions/setup-java@v4
      with:
        java-version: '21'
        distribution: 'temurin'
        cache: gradle

    - name: Authorize Gradle Execution Credentials
      run: chmod +x gradlew

    - name: Execute Unsigned Release Artifact Compilation
      run: ./gradlew assembleRelease

    - name: Sign Production Release Artifact Automatically
      uses: r0adkll/sign-android-release@v1
      id: sign_app
      with:
        releaseDirectory: app/build/outputs/apk/release
        signingKeyBase64: ${{ secrets.SIGNING_KEY }}
        alias: ${{ secrets.ALIAS }}
        singleKeyStore: true
        keyStorePassword: ${{ secrets.KEY_STORE_PASSWORD }}
        keyPassword: ${{ secrets.KEY_PASSWORD }}

    - name: Persistent Storage of Local Signing Artifacts
      uses: actions/upload-artifact@v4
      with:
        name: signed-release-apk
        path: ${{ steps.sign_app.outputs.signedReleaseFile }}

    - name: Generate Secure GitHub Release Draft & Inject Signed APK Binaries
      if: startsWith(github.ref, 'refs/tags/v')
      uses: softprops/action-gh-release@v2
      with:
        files: ${{ steps.sign_app.outputs.signedReleaseFile }}
        draft: true
        prerelease: false
        name: Release ${{ github.ref_name }}
        body: |
          ### Automated Open-Source Software Release
          * Changelog information generated dynamically for tag context: ${{ github.ref_name }}
          * Please review structural changes before publishing this update profile publicly.
Use code with caution.

🏁 5. Executing Production Software Updates

When you are ready to publish an app update to your users, bypass traditional manual browser-based uploading workflows entirely. Execute these instructions directly within your local workstation development terminal:
bash
# Step 1: Assign a structured release tag metadata coordinate locally
git tag v1.0.0

# Step 2: Push the code tag straight to your remote repository origin
git push origin v1.0.0
Use code with caution.

Automation Outcome

The moment the tag hits GitHub, the cloud runner fires up, processes your code, links your key parameters securely behind the scenes, and builds your application.
Once complete, you can open your web browser, navigate straight to the Releases tab of your repository, open the newly populated Draft v1.0.0, fill out your changelog notes, and publish the update live to your community!
Now that your primary architectural pipeline guide is complete, would you like me to add code segments to this document to automatically produce a SHA-256 integrity checksum file alongside your APK, or should we look into establishing F-Droid metadata automation parameters next?

## Sign an already-built APK in an isolated step

- Require the expected certificate SHA-256, package, version code and name, and the complete set of ABI outputs. Refuse an existing output folder.
- Accept exactly one key source: a local path or a Base64 secret written to a mode-600 temporary file.
- Pass passwords to `apksigner` as `env:NAME`, never as arguments, and do not forward its error output to public logs.
- Check `zipalign`, the signer, and that release builds are not debuggable; remove signing variables from the environment of later inspection tools.
- Publish nothing until every APK passes. Write the mapping file, a receipt with source commit and run, and `SHA256SUMS`.
- A "next version code" helper only suggests. Take the maximum of the local counter, published codes and distributed codes, and never reset the sequence.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*

## Version numbers that are never reused

- Reserve a version code under a lock before packaging starts. A failed build consumes it; `clean` does not reset it.
- Compile, test, lint and dry-run tasks should not advance it.
- For releases from several machines, reserve from a shared registry (for example protected tags) and allow a minimum floor without replacing the local counter.
- Keep debug, demo and production on separate application IDs, and do not move between debug and production signers as if it were an update.
- Publish `SHA256SUMS` and the signer fingerprint: the checksum verifies the bytes, the certificate identifies the signer.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
