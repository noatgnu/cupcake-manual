Title: Dictation and Translation
Order: 09
Summary: Transcribing audio notes in English and other languages, translating them to English, and teaching Cupcake the gene, reagent and instrument names your lab uses.

Cupcake transcribes the audio and video annotations you record during a session and keeps the transcript with the
recording. Recordings in other languages can also be translated to English on your device. **Dictation terms** teach the
transcription engine the names your lab uses, so a note about RAB8A or Superdex 75 comes out spelled correctly.

## Choosing a transcription engine

Open **Settings**, select **Transcription**, and pick an engine under **Engine**:

- **Apple** uses Apple's speech recognition. It needs no download and works well for English. For other languages it
  may need an internet connection if your device has no on-device model for that language.
- **WhisperKit** runs OpenAI Whisper models entirely on your device. Download a model under **WhisperKit Models** and
  select it. Larger models are slower to download and run but noticeably more accurate.

For dictation in a language other than English, **WhisperKit** with the largest model your device can run gives the best
results. In our testing with French, German, Spanish, Chinese and Japanese lab notes, the turbo model kept about four in
five key details (amounts, temperatures, gene names) through transcription and translation, compared with about half
for the Apple engine. The small model is a reasonable middle ground; the base and tiny models are only suitable for
short, simple notes.

If you sign in to more than one server, **Override for This Instance** lets one server use a different engine.
Downloaded models are shared across all instances.

## Recording in another language

When you add an **Audio** annotation, choose the language you will speak from **Spoken Language** before recording.
Cupcake offers English, Spanish, French, German, Chinese (Simplified) and Japanese. If you choose Chinese (Simplified),
Cupcake writes the transcript in Simplified characters even when the model produces Traditional ones.

If the Apple engine has no on-device model for the language you chose, the sheet tells you that transcription will use
network recognition and needs an internet connection.

## Recording several notes in a row

When you save an audio note on a step, the sheet closes straight away and Cupcake transcribes the recording on your
device in the background. You can record the next note while the first one is still being transcribed. Notes are
transcribed one at a time, oldest first, and each note shows **Waiting to transcribe on this device…** or **Transcribing
on this device…** until its transcript appears.

![](shot:steps-ios/dictation-04-record)

![](shot:steps-ios/dictation-05-queued)

![](shot:steps-ios/dictation-06-transcribed)

On iOS 26 and later, transcription carries on for a while if you leave Cupcake, and the system shows its progress. On
earlier versions it pauses when you leave. Either way, anything left unfinished resumes the next time you open Cupcake.
Tap **Cancel** beside a note to stop transcribing it on your device; your Cupcake server then transcribes it instead. If
a recording cannot be transcribed on your device, it is handed to the server in the same way.

## Translating a transcript to English

When your spoken language is not English, Record Audio Note shows **Also translate to English**. Switch it on before you
tap **Save**. Once the note is transcribed, the English translation is saved with the recording and appears under the
original transcript.

Translation uses Apple's on-device translation and needs iOS 26 or later. The switch only appears once the language is
downloaded for translation on your device; you can download languages in Settings > Apps > Translate > Downloaded
Languages.

Translations are only as good as the transcript they start from. Read the original transcript before relying on the
English version, especially for numbers and gene names.

## Dictation terms

Dictation terms are names the engine should expect to hear: genes and proteins, reagents, cell lines, columns and
instruments. Cupcake keeps three lists and combines them whenever you record:

- **My Dictation Terms**, in **Settings > Transcription**, are your own terms. They are used in every session you run
  and are private to your account.
- **Project terms** are listed on a project's page. Open **Jobs**, then the folder button (**Projects**) in the
  toolbar, and select a project. Everyone in the project shares them, and they are used when dictating in that
  project's sessions.
- **Protocol terms** are opened with the speech bubble button (**Dictation Terms**) in a protocol's
  toolbar. Everyone who can see the protocol shares them, and they are used in every session of that protocol.

Cupcake also adds the protocol's own step text and reagent names automatically, so you only need to add names that do
not already appear in the protocol.

![](shot:steps-ios/dictation-02-project-terms)

![](shot:steps-ios/dictation-03-protocol-terms)

To add a term, type it under **Term** exactly as it should be written, for example `RAB8A`, and tap **Add**. Use the
pencil button beside a term to edit it, and the minus button to remove it. Terms someone else added to a shared list can
only be changed by people who can edit that project or protocol.

### Telling Cupcake how a term is said

Names said letter by letter and number by number need nothing extra. Cupcake already turns `rab eight a` and
`rab 8a` into `RAB8A`, as long as `RAB8A` is a term or appears in the protocol. Some names are not said the way
they are written, though. Fill in **Said as** with the way people say the term, for example `lark two` for `LRRK2`.
When the transcript contains the spoken form, Cupcake replaces it with the term as written.

![](shot:steps-ios/dictation-01-my-terms)

**Said as** matches words written in the Latin alphabet. It does not yet match a name written in another script, such
as katakana in a Japanese transcript.

### Terms in other languages

Lab notes in another language often contain English words such as "western blot", "knockout" or "SDS-PAGE", and these
are the words engines most often get wrong. Adding them as dictation terms helps WhisperKit recognise them inside
French, German, Spanish, Chinese or Japanese speech. The Apple engine uses dictation terms for English only.

### Working offline and backups

You can add, edit and remove dictation terms without a connection. Changes are queued and sync the next time you
connect. Dictation terms are included in encrypted backups, so they come back when you restore a notebook (see
[Backup and Recovery]({filename}backup-and-recovery.md)).
