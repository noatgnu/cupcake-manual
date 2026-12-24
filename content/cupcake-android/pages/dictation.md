Title: Dictation and Translation
Order: 11
Summary: Transcribing audio notes in English and other languages, translating them to English, and teaching Cupcake LIMS the gene, reagent and instrument names your lab uses.

Cupcake LIMS transcribes the audio and video annotations you record during a session and keeps the transcript with the
recording. Recordings in other languages can also be translated to English on your device. **Dictation terms** teach the
transcription engine the names your lab uses, so a note about RAB8A or Superdex 75 comes out spelled correctly.

## Choosing a transcription engine and language

Open **More**, then **Settings**, and select **Transcription**. Under **Engine**, choose:

- **Device** to use your phone's built-in speech recognition. It needs no download, but how well it handles languages
  other than English depends on your phone.
- **Whisper** to run OpenAI Whisper models entirely on your device. Download a model under **Whisper Models** first. Use
  a **multilingual** model for any language other than English; the **English** models only understand English.
- **Server only** to send recordings to your Cupcake server for transcription.

Choose the language you will speak under **Spoken Language**: English, Spanish, French, German, Chinese (Simplified) or
Japanese. The spoken language is shared across all your server instances; only the engine can differ per instance,
under **This Instance**.

For dictation in a language other than English, **Whisper** with the **Small (multilingual)** model gives the best
results Cupcake LIMS offers. In our testing with French, German, Spanish, Chinese and Japanese lab notes, the small
model kept about two in three key details (amounts, temperatures, gene names) through transcription and translation. The
tiny and base models are only suitable for short, simple notes.

If you choose Chinese (Simplified), Cupcake LIMS writes Whisper transcripts in Simplified characters even when the model
produces Traditional ones. This needs Android 10 or later.

## Recording several notes in a row

When you save an audio note, the dialog closes straight away and Cupcake LIMS transcribes the recording on your device
in the background. You can record the next note while the first one is still being transcribed. Notes are transcribed
one at a time, oldest first, and each note shows **Waiting to transcribe on this device…** or **Transcribing on this
device…** until its transcript appears.

![](shot:steps-android/dictation-05-queued)

While notes are waiting, Android shows a **Transcribing** notification. Transcription carries on if you leave Cupcake
LIMS, and anything left unfinished resumes the next time the app runs. Tap **Cancel** beside a note to stop
transcribing it on your device; your Cupcake server then transcribes it instead. If a recording cannot be transcribed on
your device, it is handed to the server in the same way.

This applies when your engine is **Whisper** or **Device** and the spoken language is available on your phone. With
**Server only**, recordings are transcribed by your server after they upload.

## Translating a transcript to English

When your spoken language is not English, the recording dialog shows **Also translate to English**. Switch it on before
you tap **Save**. Once the note is transcribed, the English translation is saved with the recording and appears under
the original transcript.

![](shot:steps-android/dictation-04-record)

![](shot:steps-android/dictation-06-transcribed)

Translation runs on your device using Google ML Kit. The first time you translate from a language, ML Kit downloads that
language's offline model from Google (see [Privacy]({filename}privacy.md)). Gene names and other identifiers keep the
exact spelling from the original transcript, so `RAB8A` stays `RAB8A` rather than becoming `Rab8a`.

Translations are only as good as the transcript they start from. Read the original transcript before relying on the
English version, especially for numbers and gene names.

## Dictation terms

Dictation terms are names the engine should expect to hear: genes and proteins, reagents, cell lines, columns and
instruments. Cupcake LIMS keeps three lists and combines them whenever you record:

- **My Dictation Terms**, at the bottom of **Settings > Transcription**, are your own terms. They are used in every
  session you run, are private to your account, and sync to your account on each server you sign in to.
- **Project terms** are listed under **Dictation Terms** on a project's page. Open **More**, then **Projects**, and
  select a project. Everyone in the project shares them, and they are used when dictating in that project's sessions.
- **Protocol terms** are opened from a protocol's overflow menu with **Dictation terms**. Everyone who can see the
  protocol shares them, and they are used in every session of that protocol.

Cupcake LIMS also adds the protocol's own step text and reagent names automatically, so you only need to add names that
do not already appear in the protocol.

![](shot:steps-android/dictation-02-project-terms)

![](shot:steps-android/dictation-03-protocol-terms)

To add a term, type it under **Term** exactly as it should be written, for example `RAB8A`, and tap **Add**. Tap
**Edit** or **Remove** beside a term to change it. Terms on a shared list can only be changed by people who can edit
that project or protocol.

### Telling Cupcake LIMS how a term is said

Names said letter by letter and number by number need nothing extra. Cupcake LIMS already turns `rab eight a` and
`rab 8a` into `RAB8A`, as long as `RAB8A` is a term or appears in the protocol. Some names are not said the way
they are written, though. Fill in **Said as** with the way people say the term, for example `lark two` for `LRRK2`.
When the transcript contains the spoken form, Cupcake LIMS replaces it with the term as written.

![](shot:steps-android/dictation-01-my-terms)

**Said as** matches words written in the Latin alphabet. It does not yet match a name written in another script, such
as katakana in a Japanese transcript.

### Terms in other languages

Lab notes in another language often contain English words such as "western blot", "knockout" or "SDS-PAGE", and these
are the words engines most often get wrong. Adding them as dictation terms helps Whisper recognise them inside French,
German, Spanish, Chinese or Japanese speech.

### Working offline and backups

You can add, edit and remove dictation terms without a connection. Changes are queued and sync the next time you
connect. Dictation terms are included in encrypted backups, so they come back when you restore a notebook (see
[Backup and Recovery]({filename}backup-and-recovery.md)).
