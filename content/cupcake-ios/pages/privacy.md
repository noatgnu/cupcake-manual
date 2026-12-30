Title: Privacy policy
Order: 13
Summary: How Cupcake for iPhone, iPad, and Apple Watch handles local data, self-hosted servers, and device permissions.

- **Effective date**: December 17, 2026
- **Applies to**: Cupcake for iOS, iPadOS, and watchOS
- **Developer**: Toan Phung ([toan.phung@proteo.info](mailto:toan.phung@proteo.info))

## Overview

Cupcake is a self-hosted laboratory notebook and inventory client. You can use Cupcake offline (including its built-in interactive tutorials) or connect it to a Cupcake server operated by you, your laboratory, or your institution.

**The developer does not operate a central user-data backend for Cupcake, does not collect or sell your personal data, and does not include third-party advertising or analytics SDKs.**

## Data stored on your device

All local data stays on your device unless you choose to connect to a self-hosted server or export a backup:

- **Offline workspace and cache**: protocols, sessions, annotations, reagents, storage items, instrument metadata, and interactive tutorial records are stored locally on your device.
- **Credentials and tokens**: server URLs and authentication tokens are stored locally using Apple Keychain.
- **Apple Watch companion**: when you use a paired Apple Watch, Cupcake caches active Bench Mode steps, timers, and offline voice notes or BLE sensor readings locally on the watch and transfers them back to your paired iPhone over local WatchConnectivity links.
- **Portable backups (`.cupcakebackup`)**: encrypted backups are created only when you explicitly export them and are saved or shared only to locations you choose.

## Self-hosted server communication

When you sign in to a Cupcake server URL that you enter:

- The app communicates directly with that server over your network.
- Protocols, session notes, media attachments, inventory changes, and account credentials are sent only to the server you configured.
- The developer has no access to your self-hosted server or any data stored on it. Data processed by your server is governed by the privacy policy and administration practices of the person or institution operating that server.

## Device permissions

Cupcake requests hardware permissions only for laboratory workflows and never sends permission data to the developer:

- **Camera**: used to scan barcodes and QR codes on reagents and storage containers, and to capture photos or video annotations for protocol steps.
- **Microphone and Speech Recognition**: used to record voice notes and transcribe audio annotations and Bench Mode voice commands on-device using Apple's speech frameworks, WhisperKit, and sherpa-onnx.
- **NFC**: used to read and write passive NFC tags attached to reagent bottles, storage locations, and laboratory instruments.
- **Bluetooth (BLE)**: used on iPhone, iPad, and Apple Watch to connect locally to Bluetooth Low Energy laboratory sensors (such as balances, pH meters, and temperature probes) to log readings into your protocol steps.
- **Notifications**: used to deliver local timer alerts and Bench Mode reminders.
- **Network Access**: used to connect to the self-hosted Cupcake server you configure, and to download optional models and reference data from public sources when you choose to (see below).

## On-device processing and diagnostics

Barcode scanning and text recognition run locally using Apple's on-device frameworks. Speech transcription runs locally using Apple's speech frameworks or WhisperKit, optional translation of transcripts to English uses Apple's on-device Translation framework (your device may download a language the first time you translate from it), and the Bench Mode wake word runs locally using sherpa-onnx. Cupcake does not embed advertising networks, behavioral tracking, or third-party crash or analytics collectors. Platform-level crash diagnostics are controlled strictly by your Apple OS privacy settings.

## Optional downloads from public sources

Some features download files from public hosting services the first time you use them. These downloads fetch files only; they do not include your account, your server address, or any of your laboratory data:

- **Ontology snapshots**: prebuilt ontology databases for offline lookup are downloaded from the Cupcake GitHub releases page.
- **Speech-to-text models**: WhisperKit models are downloaded from Hugging Face when you select a transcription model.
- **Bench Mode wake-word model**: the hands-free wake-word model is downloaded from the sherpa-onnx GitHub releases page.
- **Help**: the in-app manual link opens this manual on GitHub Pages in your browser.

These services may log standard request information such as your IP address under their own privacy policies.

## Data retention and deletion

- **Local device data**: you can delete local data at any time by signing out, removing a server account inside the app, resetting tutorials, or uninstalling the app.
- **Sign-in on the server**: signing out, or removing a server account, also asks the server to cancel the device token this app signed in with, so a copy of it stops working. If the device is offline at the time, remove the token from your profile's device token list in Cupcake on the web.
- **Self-hosted server data**: retention, export, and deletion of data synced to your self-hosted Cupcake server are managed by your server's administrator.

## Children's privacy

Cupcake is designed for scientific and laboratory professionals and students in academic or industrial environments. It is not directed to children under 13, and the developer does not knowingly collect personal information from children.

## Changes to this policy

If this Privacy Policy is updated, the revised version will be published in this manual with an updated effective date.

## Contact

If you have questions about this Privacy Policy, contact Toan Phung at [toan.phung@proteo.info](mailto:toan.phung@proteo.info).
