Title: Privacy policy
Order: 14
Summary: How Cupcake LIMS for Android and Wear OS handles local data, self-hosted servers, and device permissions.

- **Effective date**: December 17, 2026
- **Applies to**: Cupcake LIMS for Android and Wear OS (`info.proteo.cupcakelims`)
- **Developer**: Toan Phung ([toan.phung@proteo.info](mailto:toan.phung@proteo.info))

## Overview

Cupcake LIMS is a self-hosted laboratory notebook and inventory client. You can use Cupcake offline (including its built-in interactive tutorials) or connect it to a Cupcake server operated by you, your laboratory, or your institution.

**The developer does not operate a central user-data backend for Cupcake LIMS, does not collect or sell your personal data, and does not include third-party advertising or analytics SDKs.**

## Data stored on your device

All local data stays on your device unless you choose to connect to a self-hosted server or export a backup:

- **Offline workspace and cache**: protocols, sessions, annotations, reagents, storage items, instrument metadata, and interactive tutorial records are stored locally on your device.
- **Credentials and tokens**: server URLs and authentication tokens are stored locally using Android Keystore and `EncryptedSharedPreferences`.
- **Wear OS companion**: when you use a paired Wear OS watch, Cupcake caches active Bench Mode steps, timers, and offline voice notes or BLE sensor readings locally on the watch and transfers them back to your paired phone over the Android Wearable Data Layer.
- **Portable backups (`.cupcakebackup`)**: encrypted backups are created only when you explicitly export them and are saved or shared only to locations you choose.

## Self-hosted server communication

When you sign in to a Cupcake server URL that you enter:

- The app communicates directly with that server over your network.
- Protocols, session notes, media attachments, inventory changes, and account credentials are sent only to the server you configured.
- The developer has no access to your self-hosted server or any data stored on it. Data processed by your server is governed by the privacy policy and administration practices of the person or institution operating that server.

## Device permissions

Cupcake LIMS requests hardware permissions only for laboratory workflows and never sends permission data to the developer:

- **Camera**: used to scan barcodes and QR codes on reagents and storage containers, and to capture photos or video annotations for protocol steps.
- **Microphone**: used to record voice notes and run on-device speech-to-text transcription and hands-free Bench Mode commands using whisper.cpp and Sherpa-ONNX.
- **NFC**: used to read and write passive NFC tags attached to reagent bottles, storage locations, and laboratory instruments.
- **Bluetooth (BLE)**: used on Android and Wear OS to connect locally to Bluetooth Low Energy laboratory sensors (such as balances, pH meters, and temperature probes) to log readings into your protocol steps. Location is not collected through Bluetooth scanning (`neverForLocation` on Android 12 and newer; legacy `ACCESS_FINE_LOCATION` is requested only on Android 11 and older where required by the OS for BLE discovery).
- **Notifications**: used to deliver local timer alerts and Bench Mode reminders.
- **Network Access**: used to connect to the self-hosted Cupcake server you configure, and to download optional models and reference data from public sources when you choose to (see below).

## On-device processing and third-party libraries

Cupcake LIMS performs barcode scanning, optical character recognition (OCR), speech recognition, and optional text translation locally on your device:

- Barcode scanning, text recognition, and optional translation use Google ML Kit on-device libraries. If you invoke translation for a new language pair, ML Kit downloads the required offline language model from Google.
- Speech transcription runs offline on-device using whisper.cpp, and the Bench Mode wake word runs offline on-device using Sherpa-ONNX.
- The optional Bench Mode assistant runs a small language model offline on-device.
- Cupcake LIMS does not embed advertising networks, behavioral tracking, or third-party crash or analytics collectors. Platform-level crash diagnostics are controlled strictly by your Android OS and Google Play settings.

## Optional downloads from public sources

Some features download files from public hosting services the first time you use them. These downloads fetch files only; they do not include your account, your server address, or any of your laboratory data:

- **Ontology snapshots**: prebuilt ontology databases for offline lookup are downloaded from the Cupcake GitHub releases page.
- **Speech-to-text models**: whisper.cpp models are downloaded from Hugging Face when you select a transcription model.
- **Bench Mode wake-word model**: the hands-free wake-word model is downloaded from the sherpa-onnx GitHub releases page.
- **Bench Mode assistant model**: the optional on-device language model (Qwen2.5-1.5B-Instruct) is downloaded from Hugging Face when you enable it.
- **Translation models**: Google ML Kit downloads offline language models from Google when you first translate a new language pair.
- **Help**: the in-app manual link opens this manual on GitHub Pages in your browser.

These services may log standard request information such as your IP address under their own privacy policies.

## Data retention and deletion

- **Local device data**: you can delete local data at any time by signing out, removing a server account inside the app, resetting tutorials, clearing app data in Android Settings, or uninstalling the app.
- **Sign-in on the server**: signing out, or removing a server account, also asks the server to cancel the device token this app signed in with, so a copy of it stops working. If the device is offline at the time, remove the token from your profile's device token list in Cupcake on the web.
- **Self-hosted server data**: retention, export, and deletion of data synced to your self-hosted Cupcake server are managed by your server's administrator.

## Children's privacy

Cupcake LIMS is designed for scientific and laboratory professionals and students in academic or industrial environments. It is not directed to children under 13, and the developer does not knowingly collect personal information from children.

## Changes to this policy

If this Privacy Policy is updated, the revised version will be published in this manual with an updated effective date.

## Contact

If you have questions about this Privacy Policy, contact Toan Phung at [toan.phung@proteo.info](mailto:toan.phung@proteo.info).
