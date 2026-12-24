# Meeting Assistant — User Guide (version 6.48)

What was new in each version is in [CHANGELOG.md](CHANGELOG.md); longer notes on older versions are in [Guide-history-EN.md](Guide-history-EN.md).

1. [Start in 5 minutes](#1-start-in-5-minutes)
2. [Which mode for what](#2-which-mode-for-what)
3. [During a meeting](#3-during-a-meeting)
4. [For an interview](#4-for-an-interview)
5. [Reading the screen](#5-reading-the-screen)
6. [The overlay and screen sharing](#6-the-overlay-and-screen-sharing)
7. [After the meeting](#7-after-the-meeting)
8. [Videos, files and links](#8-videos-files-and-links)
9. [Services](#9-services)
10. [Without internet: models on this computer](#10-without-internet-models-on-this-computer)
11. [What is sent where](#11-what-is-sent-where)
12. [If something goes wrong](#12-if-something-goes-wrong)
13. [All keys](#13-all-keys)

---

## 1. Start in 5 minutes

The first time, the **guided start** opens by itself. You can open it again in **Setup › More › Open the guided start again**.

1. **What do you need?** Text only, text and translation, or interview help.
2. **Languages.** The language spoken in the meeting, and the language you read best.
3. **A service.** The simplest is Groq: open [console.groq.com/keys](https://console.groq.com/keys), press **Create API Key**, copy the key, paste it and press **Connect**. It is free. From Iran you need a VPN.
4. **Sound.** Choose your microphone and headphones, press the test, speak and play a video. Both bars must move.
5. **Try it now.** The computer says one question out loud; you see its text, the translation and an answer. (If Windows has no voice for the language, it asks you to play a short video instead.) Press **Stop**.

In a real meeting: put on headphones and press **Start** (F9) when it begins. To stop, press F9 twice.

**The window in Persian:** press **نمایش برنامه به فارسی** on the start page, or choose it in **Setup › More › Display › Language of the program**. Only the menus and messages change, not the languages of your meeting. The same place brings English back.

## 2. Which mode for what

Choose the mode at the top, before Start.

| Mode | For | What is heard |
|---|---|---|
| **Meeting** | Zoom, Teams, Meet, a call on the computer | your microphone = you, the computer's sound = the other side |
| **In person** | someone in front of you, a phone on speaker | only the microphone; press **Learn my voice** once so that your lines are known |
| **Video** | a film or video, like subtitles | only the computer's sound |
| **Screen** | questions on your screen | nothing |

## 3. During a meeting

- **Left: what is said**, with the translation under it. Words that are still being spoken are pale until the sentence is finished.
- **Right: the suggested answer.** The first sentence is bold: you can start with it at once. The meaning in your language is under it.
- **No answer came?** Press **Answer now** (F2). For an older line, point at it and press **Answer this**.
- **A new question while you read:** the answer on screen stays until you are done; press **Space** to see the new one.
- **Select words** in a line to have them explained or answered.
- **A line was heard wrong:** press the pencil, correct it, press Enter. Its translation and answer are written again.
- **Pause** (F8): nothing is heard or sent. **Mark** (F7): marks an important moment.
- **Say in Persian** (or your language, F6): mute yourself in the call, say it in your language, and read the sentence to say.
- **Coach:** one line of advice above the answer. **Ask** (F4) says what to do now, **Details** shows more.
- **Focus** (F10): only the question and its answer, large.
- **My notes:** below the answer.

If the connection or a service fails, what is said is kept for 15 minutes and written when it works again.

## 4. For an interview

Before:

1. **Setup › Me & answers › About you:** your background, or a CV file (Word, PDF, text). Answers use only these facts. What is missing appears as [years] or [your name].
2. **Setup › Meeting:** the topic in the first line, the company below it, and the **job advert**.
3. **Setup › Me & answers › Try this style** writes one real answer in the style you chose.
4. **Tools › Prepare for the job:** likely questions and a checklist.
5. **Tools › Practice interview:** questions one by one; your answer is graded.

**Several jobs?** Setup › Meeting › Job or occasion › **New…** makes one entry for each. Topic, advert, About you, style, technical words and languages then change together, also on the start page.

During: read the first sentence, then speak in your own words. **Tools › Help me say** turns a rough idea into a sentence.

Some companies forbid such help in an interview and may treat it as cheating. Check the rules first.

## 5. Reading the screen

- **F3** reads what you chose in **Tools › Read my screen** (whole screen, the window in front, or an area).
- **Shift+F3** lets you draw a box around the question. This is the safest: only the box is sent.
- From any other program: **Ctrl+Alt+D** draws an area, **Ctrl+Alt+S** reads the screen. They work during a meeting or while the overlay is on.
- The first time, the program says which service gets the picture; nothing is sent before that. With a key from another program, the second press sends it.

It needs an online service that can read pictures. **Who reads the picture** is chosen in Setup › Services › Who does what.

## 6. The overlay and screen sharing

The **Overlay** (Ctrl+Alt+O) is a see-through window over your call with the last thing they said and the answer. The mouse goes through it.

- Move it: **Ctrl+Alt+M**, then the arrow keys or the mouse.
- How see-through it is, and where: **Setup › More › Overlay and screen sharing**.
- It is hidden from screen sharing on Windows 10 version 2004 or newer. The main window is hidden only if you turn that on in the same place.
- **Check it once from a second device before you rely on it.**

## 7. After the meeting

- **Summary:** what was discussed, the questions, key points, decisions and action items, in your language.
- **How did I do?** a review with tips (at least three lines).
- **Tools › Full notes:** your notes, completed from the transcript.
- **Tools › Export:** Word, PDF, subtitles or text. Under **What goes into the file** you can leave parts out, for example your own notes or the answers; **Preview** shows the text first.
- **Continue last** (Shift+F9) goes on in the same file.
- **Tools › Decisions and tasks:** who does what, by when, and the sentence it comes from. Check that sentence: the AI can misread something. Tick what is done.
- **Tools › Past meetings:** every saved meeting. Click one to open it again (read, summary, tasks, export), or search in all of them. The bin deletes one meeting completely, with its sound and exports; this cannot be undone. Copies you saved elsewhere stay.

The files are in the `meetings` folder: press **Open folder** at the bottom right.

## 8. Videos, files and links

- **Something playing now:** Video mode, then **Start subtitles**.
- **A recording or a YouTube link:** **Transcribe a file…** above the transcript. For a link and for m4a or mp4 the free program ffmpeg is needed; the program shows how to install it:

```
winget install Gyan.FFmpeg
```

To tell the speakers of a recording apart, choose that under **Who is speaking** before you pick the file.

## 9. Services

Three jobs need a service: speech to text, translation, answers. One service can do all three.

- **Groq:** free, with limits per minute and per day; enough for normal meetings.
- **Another one:** Setup › Services, choose it in the list, press **Add service**, paste its key, press **Test**, then **Use it for everything**. Iranian services paid in Rial are in the list; for those turn off **Connect through the VPN / proxy**.
- **Word by word:** Deepgram ($200 free credit) or OpenAI live write each word as it is spoken. Keep a Groq key or a local model next to it: if the line drops, that one continues.
- **Several services:** choose one for each job in **Who does what**.
- **Use Groq as a backup:** if the chosen service fails, Groq continues. Off: nothing goes to Groq unless you chose it.

Press **Test all parts** before an important meeting.

## 10. Without internet: models on this computer

**Speech to text** (Setup › Services › Local model): choose a model, press **Download**, then **Test on this computer**.

| Model | Size | Good for |
|---|---|---|
| tinyasr-en-fa | about 36 MB | English and Persian, light |
| small | about 485 MB | English, German and others |
| cpp-small | about 190 MB | computers with Intel or AMD graphics |
| large-v3-turbo | about 1.6 GB | the most accurate; needs a strong computer |

Then choose what it does: **Live text only**, or **All speech to text** (the sound stays on this computer).

**Translation and answers** (Setup › Services › Local AI model): a larger download, slower than an online service.

## 11. What is sent where

- **Sound** goes only to the service you chose for speech to text. With a local model for all speech to text and the Groq backup off, it does not leave the computer.
- **Text** (what is said, the topic, the job advert, About you or your CV) goes to the service that translates and answers.
- **Past meetings** stay here, except when you turn on **Also answer my question from what was said**: then your question and up to 12 matching parts (what was said, your notes, summaries) go to the service named there.
- **Pictures** of the screen go to the service chosen for reading the screen, only when you ask for it.
- **Keys, settings and meetings** stay on this computer.

- **New version:** once a day the program asks GitHub for the newest version number. Nothing about you is sent. Turn it off in Setup › More.

**To keep everything here:** turn on **Setup › Services › Everything on this computer**. It needs a local speech-to-text model and, for translation and answers, a Local AI model (section 10); the program says which one is missing. While it is on, the program refuses every connection to the internet, so reading the screen, links and downloads do not work. Turning it off brings your services back.

## 12. If something goes wrong

| What you see | What to do |
|---|---|
| **Offline**, or "cannot connect" | Turn on your VPN. Then Setup › Services › Network › **Test proxy**. |
| **The key was rejected** | Copy the whole key again; a Groq key starts with `gsk_`. |
| **Free limit reached** | Wait: it goes on by itself. Nothing is lost. |
| The microphone bar does not move | Windows Settings › Privacy & security › Microphone › turn on **Let desktop apps access your microphone**. |
| The bar of the other side does not move | Setup › Sound: choose the headphones you really hear with. For Bluetooth take **Headphones**, not Headset or Hands-Free. |
| Every sentence appears twice | Use headphones. |
| The text is wrong or in another language | Check the language in Setup › Meeting; write names and terms in Advanced › **Technical words**. |
| The answer is slow | Setup › Me & answers › **Fastest**; look at the connection time at the bottom left (under 300 ms is very good, above 800 is slow). |
| Any problem | Setup › More › **Log**: the last problem and what to do about it stand at the top. |
| Something else | Setup › More › Log › **Check audio devices**, then **Copy log**, and send the text. |

If the window does not open, send this file:

```
%LOCALAPPDATA%\Programs\Meeting Assistant\Data\app.log
```

## 13. All keys

All of them can be changed in **Setup › More › Keys**. **Try the keys** there shows what a key does without doing it, before a meeting. Of the keys from any program, Ctrl+Alt+O always works; D and S during a meeting or with the overlay on; J and K during a meeting; A, H, M and T with the overlay on.

| In the window | | From any program | |
|---|---|---|---|
| F9 | Start; twice to stop | Ctrl+Alt+O | Overlay on / off |
| Shift+F9 | Continue the last meeting | Ctrl+Alt+A | Answer now |
| F8 | Pause | Ctrl+Alt+D | Draw an area and read it |
| F2 | Answer now | Ctrl+Alt+S | Read the screen |
| Space | Show the waiting question | Ctrl+Alt+H | Ask the coach |
| F3 / Shift+F3 | Read the screen / an area | Ctrl+Alt+J | Say it in my language |
| F4 | Ask the coach | Ctrl+Alt+K | Mark |
| F6 | Say it in my language | Ctrl+Alt+M | Move the overlay |
| F7 | Mark | Ctrl+Alt+T | Video mode on / off |
| F10 | Focus | | |
