<div align="center">

# Convertitore Universale

**Converti immagini, PDF, documenti, audio e video sul tuo computer.**
Gratis, open source, senza pubblicità e senza caricare i tuoi file su internet.

[**⬇ Scarica per Windows**](https://github.com/Giordano13/convertitore-universale/releases/latest) &nbsp;·&nbsp;
[❤ Sostieni](https://paypal.me/Giordano1399) &nbsp;·&nbsp;
[Cosa converte](#cosa-converte) &nbsp;·&nbsp;
[Domande frequenti](#domande-frequenti) &nbsp;·&nbsp;
[English](#english)

![Convertitore Universale in uso](docs/anteprime/demo.gif)

</div>

## Perché usarlo

- 🔒 **Privato**: i file non lasciano mai il tuo PC. Niente siti di conversione con limiti, attese o pubblicità.
- 🖱️ **Dal tasto destro**: in Esplora risorse scegli *Converti con Convertitore Universale*, anche su più file o su una cartella intera.
- 📦 **Tanti file insieme**: metti in coda decine di file e convertili in un colpo solo, ognuno anche in un formato diverso.
- 📉 **File più leggeri per email e WhatsApp**: riduci il peso di PDF scansionati, foto e video con un clic.
- 🔎 **OCR**: trasforma foto e scansioni in testo modificabile o in PDF ricercabili, in italiano e inglese.
- 🌗 **Facile**: interfaccia chiara in italiano o inglese, tema chiaro e scuro, anteprima e confronto prima/dopo.

## Cosa converte

| Tipo | Da | A |
|---|---|---|
| 🖼️ Immagini | JPG, PNG, WEBP, AVIF, HEIC (iPhone), GIF, BMP, TIFF, ICO, TGA, PCX, SVG, foto RAW (NEF, CR2, CR3, ARW, DNG…) | JPG, PNG, WEBP, AVIF, HEIC, BMP, TIFF, GIF, ICO, PDF, testo con OCR |
| 📄 PDF | PDF | Word, testo, HTML, EPUB, immagini (una per pagina) |
| 🛠️ Strumenti PDF | — | **Riduci peso**, **proteggi o sblocca con password**, **estrai le immagini**, unisci, dividi, ruota, PDF ricercabile con OCR, immagini → un PDF |
| 📝 Documenti | Word, ODT, RTF, DOC, testo, Markdown, HTML, EPUB | PDF, Word, ODT, RTF, EPUB, HTML, testo |
| 📊 Tabelle | Excel, ODS, XLS, CSV, TSV, JSON, JSONL | Excel, ODS, CSV, TSV, JSON, JSONL, PDF |
| 📽️ Presentazioni | PowerPoint, ODP | PDF, PPTX, ODP |
| 🎵 Audio | MP3, WAV, FLAC, OGG, AAC, M4A, OPUS, AIFF, WMA | MP3, WAV, FLAC, OGG, AAC, M4A, OPUS, AIFF |
| 🎬 Video | MP4, MKV, MOV, AVI, WEBM, WMV, MPEG | MP4, MKV, MOV, AVI, WEBM, GIF animata, solo audio MP3/WAV |
| 🗜️ Archivi | ZIP, 7Z, TAR, TAR.GZ, TAR.BZ2, TAR.XZ | ZIP, 7Z, TAR, TAR.GZ, TAR.BZ2, TAR.XZ |
| 💬 Sottotitoli | SRT, VTT | SRT, VTT |

Puoi anche **ridurre una foto sotto un peso preciso** (per esempio 200 KB per i moduli online), **normalizzare il volume** di audio e video, salvare i risultati accanto agli originali, ridimensionare, ritagliare, aggiungere una filigrana, tagliare audio e video, rimuovere i dati EXIF, verificare l’impronta SHA-256 e sorvegliare una cartella per convertire in automatico i nuovi file.
L’elenco completo è nel [manuale delle conversioni](docs/MANUALE_CONVERSIONI.md).

<p align="center">
  <img src="docs/anteprime/v2.2-italiano-scuro.png" width="49%" alt="Interfaccia in italiano, tema scuro">
  <img src="docs/anteprime/v2.2-english-light.png" width="49%" alt="Interfaccia in inglese, tema chiaro">
</p>

## Installazione

1. Vai alle [**release**](https://github.com/Giordano13/convertitore-universale/releases/latest) e scarica `ConvertitoreUniversale-Setup-….exe`.
2. Aprilo e scegli **Completa** (tutte le conversioni) oppure **Base** (immagini, PDF, testo e archivi).
3. Fatto: trovi il programma nel menu Start e nel tasto destro dei file.

Preferisci non installare nulla? Scarica la **versione portable** (`…-Portable-….zip`), estraila e apri `Convertitore.exe`.

Requisiti: Windows 10 o 11 a 64 bit. Audio/video, Office e OCR usano programmi gratuiti (FFmpeg, LibreOffice, Tesseract) che il setup installa per te se li scegli.

## Domande frequenti

**Windows dice «Windows ha protetto il PC». È pericoloso?**
No. L’avviso compare perché il setup non ha ancora una firma digitale a pagamento. Clicca **Ulteriori informazioni → Esegui comunque**. Il codice è tutto pubblico qui su GitHub e ogni release ha il file `SHA256SUMS.txt` per verificare che il download non sia stato modificato.

**È davvero gratis?**
Sì, per sempre, senza pubblicità né account. Il codice è open source con licenza [AGPLv3](LICENSE). Se ti è utile, puoi lasciare una ⭐ al progetto: aiuta altre persone a trovarlo.

**I miei file vengono caricati da qualche parte?**
No. Tutto avviene sul tuo PC. Il programma si collega a internet solo se lo chiedi tu: per cercare aggiornamenti o installare i componenti opzionali.

**Dov’è la voce del tasto destro su Windows 11?**
In **Mostra altre opzioni** (oppure Maiusc + clic destro). La trovi anche in *Invia a → Convertitore Universale*.

**Ho trovato un problema o vorrei un nuovo formato.**
Apri una [segnalazione](https://github.com/Giordano13/convertitore-universale/issues): ogni suggerimento è benvenuto.

## Sostieni il progetto

Il Convertitore Universale è gratis e lo resterà. Se ti fa risparmiare tempo, puoi offrire un caffè allo sviluppatore:
**[❤ Dona con PayPal](https://paypal.me/Giordano1399)**. Anche una ⭐ su GitHub o condividerlo con un amico aiuta tantissimo.

## Novità della 2.3

**Peso massimo foto** in KB per i siti che accettano solo file piccoli, uscita **AVIF e HEIC**, **password sui PDF** (proteggi e sblocca), **estrazione delle immagini** dai PDF, **normalizzazione del volume**, opzione **Salva accanto all’originale** e **notifica** a fine coda. Dettagli nelle [note di rilascio](docs/NOTE_RELEASE_2.3.0.md).

## Novità della 2.2

Tasto destro di Esplora risorse, *Riduci peso PDF*, preset *Email e WhatsApp*, interfaccia in inglese e versione portable. Dettagli nelle [note di rilascio](docs/NOTE_RELEASE_2.2.0.md).

---

## English

**Universal Converter** is a free, open-source Windows app that converts images, PDFs, documents, spreadsheets, audio, video, archives and subtitles **entirely on your computer**: nothing is uploaded.

- Right-click any file or folder in Explorer → *Convert with Universal Converter*.
- Batch conversion with a queue, presets, resize, crop, watermark and trim.
- Shrink PDFs and photos for email and WhatsApp, or keep a photo under an exact size in KB; OCR for scans (Italian and English).
- Password-protect or unlock PDFs, extract their images, normalize audio volume; AVIF and HEIC output.
- Interface in English or Italian, light and dark themes. Portable edition available.

[**⬇ Download for Windows**](https://github.com/Giordano13/convertitore-universale/releases/latest): run the setup, or extract the portable ZIP. If SmartScreen warns about an unrecognized app, click **More info → Run anyway**: the installer is not code-signed yet, and SHA-256 checksums are published with every release.

Like it? You can [support the project with PayPal ❤](https://paypal.me/Giordano1399) or leave a ⭐.

---

## Per sviluppatori

I sorgenti sono in `app/` (Python + PyQt6), `native/` (modulo C++ per SHA-256), `tools/`, `installer/` (Inno Setup) e `tests/`.

```bash
python -m pip install -r requirements-test.txt
```

```bash
PYTHONPATH=app QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -v
```

Il workflow **Crea setup Windows (bozza)** compila l’app, il setup, lo ZIP portable, gli hash e i manifest per gli aggiornamenti e per WinGet, poi li conserva come artifact da verificare. Non pubblica nulla da solo. Su Windows puoi usare anche **CreaSetup.bat** (servono Visual Studio Build Tools e Inno Setup 6.3+).
Procedura completa di rilascio: [docs/PUBBLICAZIONE.md](docs/PUBBLICAZIONE.md).

## Licenza e sostegno

Codice distribuito con licenza **GNU AGPLv3**: [LICENSE](LICENSE). Le dipendenze conservano le rispettive licenze.
Le donazioni sono volontarie e passano da [PayPal](https://paypal.me/Giordano1399): il programma apre solo il link nel browser e non raccoglie dati di pagamento.
