# Changelog

All notable changes. The full user guide is in [Guide-EN.md](Guide-EN.md) and [Guide-FA.md](Guide-FA.md).

## [6.50]

- The language link is gone from the start page. The language of the program is changed in Setup › More › Display.

## [6.49]

Small corrections after 6.48.

- **Better advice for the last problem** (Setup › More › Log): unfinished downloads, a full disk, files that cannot be
  read, a busy local model, a service without an answer and many more now have their own advice instead of "try once
  more"; some that named the wrong cause are corrected.
- **PDF of a meeting that only has questions from the screen:** when those are left out, the message says so instead of
  "The transcript is empty".
- **Very narrow browser windows:** the buttons at the top go to a second row instead of running off the window, and the
  active mode keeps its name there too.

## [6.48]

Five small things that were still missing.

- **Choose what goes into an export** (Tools › Export): leave out translations, answers, marked moments, the summary, your
  own notes, the coach, what was read from the screen, or what the meeting is about. **Preview** shows the text before
  any file is made. The choice is kept for the next export and also used for the PDF.
- **The active mode keeps its name** in a narrow window; before, only icons were left.
- **Past meetings say where they are sent:** next to "Also answer my question from what was said" stands the name of the
  service that would get your question and the matching parts, before you press Search.
- **The last problem and what to do about it** stand at the top of the Log, with a button to the right page of Setup.
- **Try it without a meeting:** a sample in Setup › More › Display that follows your theme and sizes, "Try this style" for
  a real answer in the style you wrote, and "Try the keys" (Setup › More › Keys): press any key to see its name; nothing
  is done.

## [6.47]

The program in Persian, next to English.

- **The window can be Persian** (فارسی): menus, buttons, explanations and messages, laid out from right to left, in the
  main window and in the overlay. Choose it on the start page or in Setup › More › Display. English stays the default:
  after the update everything looks as before.
- Only the words of the program change. The languages of the meeting, the translation and the answers stay as you chose
  them, and what was said, your notes, names, topics and files are shown exactly as they are.
- Names of services, models and keys stay English. The log, the exported files and a few boxes drawn by Windows itself
  are still English.

## [6.46]

Your meetings, your jobs, your computer.

- **Past meetings** (Tools › Past meetings): a list of everything saved, with date, topic, length and size. Open any of
  them again to read, summarize, list the tasks or export; search in the same window.
- **Delete a meeting completely**: its text, answers, backup, kept sound, the files exported next to it and the copy kept
  for "Continue". It cannot be undone, so it is asked first. The words of a meeting are no longer written in the log.
- **One entry for each job** (Setup › Meeting › Job or occasion): topic, job advert, About you, answer style, technical
  words, languages and type of meeting change together with one choice, also on the start page. A finished meeting keeps
  the topic it had.
- **Everything on this computer** (Setup › Services): one switch. The local models do all the work and every other
  connection of the program is refused, not only the services. What is still missing is named. Turning it off brings the
  earlier choices back.
- **Decisions and tasks** (Tools): who does what, by when, and the sentence it comes from, taken word for word from the
  transcript. Tick what is done; the list is in the meeting file and its exports.
- A meeting file that you changed in another program while it is open here is never overwritten without a trace: your
  version is kept next to it (ending in `.edited`).
- **New version notice**: once a day the program asks GitHub for the newest version number and shows a link at the bottom.
  Nothing about you is sent and nothing is installed by itself; it can be turned off in Setup › More.

## [6.45]

Easier to start, easier to find.

- **Guided start**: the first time, five short steps (what you need, languages, a service, the sound, and a try-out in
  which the computer asks one question out loud, or you play a short video). Open it again in Setup › More.
- **Setup has five tabs instead of eight**: Meeting, Me & answers, Sound, Services, More. What is changed seldom is in a
  closed "Advanced" box; Features, Display, Overlay and screen sharing, Keys and Log are in More. Nothing was removed.
- **What do you need?** (text only, text and translation, interview help) is the first choice in Setup › Meeting.
- **More room for the answer**: the coach is one line, the question is shown once (a click shows the original), and My
  notes shares the row of Answer now. On a normal laptop the whole answer and its meaning fit without scrolling.
- **Test all parts** shows each result at once, tests only the parts that are on, and can be stopped.
- When the meeting file cannot be written, **Save a copy elsewhere** puts the text in another folder.
- Before the first picture of your screen goes to a service, the program says which one, also for the keys from any program
  (there the second press sends it).
- One name for the see-through window: Overlay.
- **New short guides** (English and Persian) that begin with "Start in 5 minutes"; the long notes on older versions moved
  to Guide-history-EN.md and Guide-history-FA.md.

## [6.44]

A strict check of the whole program by four independent reviewers, and what it found.

**Nothing that was said is lost any more**
- A rejected key, a service that refuses a sentence, or a connection that is away for more than two minutes no longer
  throws sentences away: another service writes them, or they are kept for 15 minutes and written when one works again
  (for example after a new key is saved).
- A failed translation is tried again by itself for about five minutes; the line also has **Try again**.
- Changing the mode during a meeting while a sound device is busy no longer leaves the meeting without any sound.

**Answers**
- A service that takes a question and stays silent no longer delays the answer by about 50 seconds: after 10 seconds
  (18 for services other than Groq) the next model answers, and the silent one rests.
- When the answer to the newest question fails, that is said right above the older answer still on screen.
- **Answer now** (F2, Ctrl+Alt+A) shows the answer you asked for at once, not behind "New question".
- In person: sentences end sooner (answers about half a second earlier), your own sentences are no longer taken for the
  other person's with a live service, and an answer no longer starts in the middle of their question.

**Sound, text and pictures go only where you chose**
- With a local model chosen, the microphone went to Groq first as soon as a key was there. Now the local model does both
  sides, and Groq helps only while "Use Groq as a backup" is on. With the backup off, Groq never steps in.
- "The window in front" no longer reads and sends the whole screen when no window is in front. A picture goes only to the
  service chosen for it, also when that one was removed or changed while the box was drawn.
- Start waits until your last change in Setup is saved: Start pressed right after choosing Screen could open the microphone.
- Removing a service, or no longer using the local model for all sound, says first who gets the data afterwards.

**Files and search**
- "Meeting saved" is only said when it is true; the copy for Continue is written again after a full disk, also in silence.
- Search stops at the newest meetings that fill the list (much faster for common words) and shows the text around the word.

**The window**
- **Help me say works again** (its button did nothing).
- The see-through window says when the meeting is paused, or a service or the connection has a problem.
- "Ready" in Setup › Services appears only when the service really answered.
- Example buttons (Cisco, Technical …) no longer erase your own text for good: **Bring my text back**.
- A summary or review written in the middle of the meeting is written again when more was said; the "Prepare for the job"
  sheet and the text in "Help me say" are kept when the window is closed.
- Focus in Video mode no longer shows an empty window; the coach's details are no longer cut off; renaming a speaker in a
  very long meeting is quick; windows keep the keyboard inside and Esc closes the right one.
- In a small window or with large text the Tools menu fits the window and all eight Setup tabs can be seen; a tab opens at its top.
- Setup › Meeting starts with the languages, Setup › Answers with "About you". Help (?) links to the full guide.
- Screen mode starts with only a service for "Reading the screen", and says when to try again after a limit.
- The guides and the README were corrected where they no longer matched the program, and say what is sent to which service.
- The teaching tip ("select words in a line …") no longer appears in the overlay, where it pushed the answer down.

## [6.43]

**TinyASR: light speech to text on your own computer, very good for Persian**
- A new kind of local model in Setup › Services › Local model: **TinyASR** (by Telegram's TinyASR project). About 36 MB
  to download, about 200 MB of memory, no graphics card, no internet, no API key. It writes punctuation.
- Compared here on the same 40 recorded sentences per language (FLEURS), words written wrong:
  Persian 10 % (Whisper small 58 %, large-v3-turbo 22 %), with other people talking in the background 13 % (70 %, 35 %).
  English 9 % (Whisper small 6.5 %, large-v3-turbo 5 %), with background voices 19 % (14 %, 8 %). So: TinyASR for Persian
  and for weak computers; for English alone in a noisy room Whisper is more accurate.
- Models for 21 language groups, among them English + Persian, Persian, English + Russian + Ukrainian, French + German,
  Arabic, Turkish. A model understands exactly the languages in its name; with two of them in the meeting it finds out by
  itself which one is spoken. Setup says so when a meeting language is missing and offers the right model.
- There is no model with English and German together: use Whisper or an online service for such a meeting.
- The engine is GPL-3.0-or-later, so the built program that contains it is distributed under the GPL
  (THIRD_PARTY.md); the source of this program stays under MIT.

## [6.42]

**Screen mode: only questions from your screen, nothing is listened to**
- New mode next to Meeting / In person / Video: **Screen**. No microphone and no computer sound are opened, and
  nothing is sent to a speech-to-text service. You take a picture of a question (draw a box around it, or the whole
  screen) and get its answer — one question after another.
- Press **Start reading**; then **Draw an area** (Shift+F3), **Whole screen**, or F3. From any other program:
  Ctrl+Alt+D draws an area, Ctrl+Alt+S reads the screen — these keys work during the whole session, with or without
  the overlay.
- Every question is kept with its number (Q1, Q2 …): go back and forth with Ctrl+← / Ctrl+→, and the session is
  saved like a meeting (summary, export, Continue).
- What the questions are about is written once in **Setup › Meeting** (and how answers should be in **Setup ›
  Answers**); it goes with every picture.
- Only a service that can read pictures is needed (no speech-to-text service, no audio device). Screen reading and
  its answers are always on in this mode; coach, "say it", meeting reminder, interview prep and files are paused
  there, and your own on / off choices apply again in the other modes.
- The mode cannot be changed to or from Screen while a session runs (Stop first).

## [6.41]

Small fixes from an outside review of the code:
- **Proxy**: a proxy that has only a password (no user name) is logged in to as well (HTTP and SOCKS5).
- A very long sentence that is cut exactly at its last moment no longer leaves an empty "speaking…" row.
- With a low microphone sensitivity, the start time of a line is no longer up to 0.15 s late.
- Local speech to text: the update at a pause is no longer skipped when the computer's sound stops in one longer
  step.
- A service that sends its answer in one piece (not streamed) is counted with its real number of tokens in
  Credit & limits, not an estimate.

## [6.40]

**Easier to read while you speak**
- **Each sentence of the answer on its own line**: the first sentence stays bold, the others follow one under the
  other, so your eyes find their place again after every look at the camera. Also in the overlay. Setup › Answers ›
  "Each sentence of the answer on its own line" turns it off (one paragraph, as before).
- The answer panel says what each block is: **They asked** on the question, **Say this** on the answer.
- The A− / A+ buttons are no longer cut off while a new question waits in the bar above the answer.
- Small windows (one column): the transcript gets a little more of the height.

**A full check of the program (four independent reviewers) — what was found and fixed**
- **Continue**: the copy of the meeting that "Continue" uses is brought up to date also when nobody speaks (before,
  a line written less than 5 seconds after the last copy reached it only with the next line or at Stop — a crash in
  a quiet minute lost it from the copy).
- **Continue never loses lines of the meeting file**: the first save after Continue keeps the file as it was once,
  next to it, as `….md.bak`.
- A half character (an emoji cut in two by a service) no longer stops the Continue copy, the export or the window's
  events for the rest of the meeting; it is replaced.
- **Starting a meeting while "Learn my voice" / "Test my voice" is still listening** no longer leaves the meeting
  running without any sound; the audio check cannot do that either.
- "Learn my voice" right after "Test for 30 seconds" is no longer cut off by that test's timer.
- **OpenAI live**: with noise but no speech on the other side for 45 seconds (while you talk), the line was wrongly
  taken for dead ("Live text stopped", backup, reopen). It is now pinged also while sound flows.
- **Live services**: after long silences the clock of the live text no longer falls behind (lines of the other side
  were stamped slightly early); a very rare error between two threads that also showed "Live text stopped" is gone.
- **Live line reopening in the middle of a sentence**: the sentence is finished by the backup service, so its
  beginning is no longer lost (and no "speaking…" row is left behind).
- A translation that comes back empty is shown as failed instead of an empty line; the coach keeps working when its
  model is resting (another model of the chain takes over); a line can no longer stay on "Writing an answer…" when its
  question continued in the next line.
- Recordings: a sentence that had to be tried again is never glued behind a later one.
- A page error written to the log never contains this run's window key.

## [6.39]

**OpenAI live speech to text**
- New service **OpenAI live** (Setup › Services › Add service): the other side's words appear while they are
  spoken, like Deepgram, using an OpenAI API key. Models: `gpt-live-transcribe` (default), `gpt-4o-transcribe`,
  `gpt-4o-mini-transcribe`. With one meeting language set, it is told that language; your technical words (glossary) are
  sent as hints.
- Everything the live service already did applies: silence after the first 2 seconds is not sent (not billed),
  Pause sends nothing, a broken line opens again by itself, and if it stops working Groq (or the local model) takes
  over. **Test** checks the key and the session; **Credit & limits** links to the OpenAI billing page (OpenAI does
  not report the balance through its API).
- The real API key is used only to open a short-lived session key; only that session key goes on the stream.
- A quiet line is kept open with pings, and a line that stops answering for 45 s is opened again. A model or setting
  that OpenAI does not accept is reported once instead of being retried all meeting.
- Switching between Deepgram and OpenAI live never sends one service's model name to the other.
- "Tell the other speakers apart" stays a Deepgram feature.

## [6.38]

- **Read my screen follows "How should suggested answers sound?"** (Setup › Answers): for example "Answer at
  university level, with the reasoning" now gives deeper answers to questions read from the screen too. (The meeting
  topic, About you and the meeting type were already used; this text was not.) The parts of the answer and the
  multiple-choice first line stay as they are.

## [6.37]

**Every key can be changed**
- New **Setup › Keys**: every action of the window (Start F9, Answer now F2, Read the screen F3, …) and every key that
  works from any program (overlay Ctrl+Alt+O, read the screen Ctrl+Alt+S, …) is listed. Click it and press the new
  keys; Esc keeps the old one, Backspace leaves the action without a key. A key that is already used, that Windows
  keeps (Alt+F4, Ctrl+C …) or that would stop typing (a plain letter) is refused with the reason. **Reset all keys**.
- Keys are read by their place on the keyboard, so a Persian or German layout does not change them. Every text and
  button in the program shows the keys as they are set.
- While a new key is being chosen, the program lets go of its keys from any program, so they can be pressed there.
- "Keys that work from any program" is one switch now; settings with Ctrl+Alt+Shift chosen keep it (their keys get
  Shift).

**Read my screen**
- Tools › Read my screen first asks what to read: **Whole screen**, **Window in front**, **Draw an area**, or **Same
  area again**. Nothing is read before you choose. The wait before the picture and what the key reads are chosen
  there too.
- When it is started from this program's window, the window steps aside (minimized) while the picture is taken, and
  comes back.
- **During a meeting, the question read from the screen goes into the meeting**: a "Screen" line in the transcript
  (the question as on the screen and its translation) and its answer in the Suggested answer panel and the overlay,
  numbered like the other questions (Q5…), shown at once, kept in the meeting file. Without a meeting the result
  is shown in Read my screen as before.
- New key from any program: **Ctrl+Alt+D** draws an area and reads it; **Ctrl+Alt+S** reads the screen. Both work
  without the overlay too (no wait: you are already on that screen).

## [6.36]

**Read only the part of the screen you want**
- Setup › Services › Reading the screen › **What is read**: the whole screen (as before), only the window in front, an
  area you draw each time, or an area you draw once and then the same area every time (kept after a restart; if
  that area is no longer on any screen, you draw it again).
- Drawing works like the Windows snipping tool: the picture is taken, the screens turn darker, you drag a box; inside
  it stays bright with a blue border. **Esc** or a right click cancels (nothing is read), and it closes by itself after
  60 seconds without a move. **Shift+F3** or **New area** draws a new area in any mode.
- The dark screen is hidden from screen sharing when the window or the overlay is hidden, never takes the keyboard
  from the meeting (Esc is caught and does not reach the program below), and the overlay stays under it.
- A small area is sent twice as big (small letters are read better); a big or tall picture is made smaller until the
  service accepts it.
- **Ctrl+Alt+S** (see-through window on) reads at once: no countdown, you are already on that screen. F3 and the
  button keep the countdown so you can switch windows first.

**A clearer answer from the screen**
- Fixed layout: the whole question translated into your language (every option too), then the answer — for a
  multiple-choice question the right option exactly as on the screen in bold and one line why; true/false or a gap:
  only the answer; a written question: the words to say; code: complete code — then what the answer means. Several
  questions are answered in order. Each part is on its own lines.
- Each line of the result is shown in its own direction (by its words: a Persian sentence with English terms stays
  right-to-left, an English answer left-to-right), in the window and in the overlay.

**Checked**
- Unit tests for every mode, cancelling, the kept area, closing during the countdown, the picture sizes and the
  prompt; a browser check of the page; a new check on a real Windows machine (CI "Screen area check") that draws boxes
  with posted and real mouse input, looks at the darkened screen's pixels, cancels in every way, checks hiding from
  capture and GDI leaks, and runs the whole job with a fake AI service. Reviewed by four independent reviewers.

## [6.35]

A strict review of the whole program by six independent reviewers (processes, display, flow, features and their
switches, performance, security and setup), every finding checked, the real ones fixed, and the fixes reviewed again.

**While you read, nothing moves**
- **The answer you are reading is never replaced.** A new question waits in a yellow bar ("New question Q5 — Show now
  Space") while the mouse is on the answer, while you speak, for 3 seconds after you stop, and — if you have not spoken
  yet — for 30 seconds after the answer appeared. Then it comes by itself. **Space** (or a click on the bar, or
  Ctrl + →) shows it at once. In the see-through window the bar says Ctrl+Alt+→.
- **The coach is two short lines while an answer is shown**: its state ("Your turn · the answer is ready", your time,
  Ask F4, Details) and the most important thing now — a warning, "now 1:40 · aim 1:00–2:00 · wrap up", or its tip. Its
  height never changes, so the answer never jumps when you start speaking or when the next question arrives. The
  waiting question sits in the answer's header, so it does not push the answer down either.
- **The answer always keeps room:** at least 40 % of its card, in small and narrow windows and at 150 % text too (the
  question block, coach and notes give way). Narrow windows give the answer 70 % of the height.
- The "Writing…" badge says which question it is for ("Writing the answer to Q3…").
- During a meeting messages are slim lines over the status bar at the bottom (never over what is said, the answer
  or its buttons), at most two; problems close by themselves after 25 seconds (the log keeps them). A small answer
  area makes the question above it shorter (one line, a click shows it all), so the answer stays in view.

**Easier and safer to use**
- **F9 during a meeting must be pressed twice** (within 3 seconds) to stop it — one slip of the finger never ends the
  interview. The Stop button still stops at once.
- **The mode (Meeting / In person / Video) is chosen before the meeting**: the switch is not in the header while a
  meeting runs (one click could drop the microphone). The mode bar is one short line during the session.
- **After Stop** a bar offers **Summary · How did I do? · Export**.
- **The last meeting after a restart**: the start screen has **Open the last meeting** — read it, summarize it, review
  it or export it, without listening.
- **Start shows "Starting… checking"**; if the services cannot be reached, the message has **Start anyway** and
  **Open Services** buttons (no hidden "press Start again").
- The status says **Setup needed** or **Offline** instead of "Ready" when nothing would work; the start screen shows the
  meeting language (with a Change button).
- **Say mode** shows "Say mode ON · F6 ends" on its button for as long as it is on.
- F2 works while you type in My notes; F8 and Shift+F9 say why when there is nothing to pause or continue.
- **F7 while someone is speaking** marks that sentence (when it is written), not the line before it.
- Help (?) and Setup › Display list the same keys, all of them (F2–F10, Space, Esc, the keys from any program), and
  only for the parts that are on; the help fits short windows.
- The Video mode has one name everywhere, and the film's sound is called "Video", not "Person 1".
- "Forget my voice" asks first.
- New users: the meeting language is English only, and your own lines are not translated (you can change both).

**Every part can be turned off — and then it is really off**
- A part that is off takes **no global key**: Ctrl+Alt+O only while the Overlay is on; the overlay's S / A / H only
  while Screen reading / Answers / Coach are on.
- **"Translation while they speak: Sentence end"** now really sends no translation while they speak — with every
  service (Groq and OpenAI previews ignored it).
- The settings, help lines and buttons of a part that is off are hidden (Answers, Overlay, Screen reading, Summary
  scores, search "also answer my question", Try the overlay, meeting reminder words).
- **The coach has one switch** (Setup › Features › Coach); the old second switch "Interview situation card" is gone
  (if you had turned it off, the coach stays off).
- Translations, answers and say-it sentences that were still waiting when you turn the part off are not sent.
- Start needs a service only for the parts that work during the meeting (prep, the review and full notes say it when
  you use them).
- Changed on purpose: "Explain" (the meaning of selected words) belongs to Translation — it is off when Translation is
  off; the check of your reply (length, pace, filler words) belongs to the Coach.

**Nothing gets lost**
- **Stop no longer throws away the last sentences** when a service was slow or at its free limit: it keeps writing them
  (up to 1½ more minutes while they still move) and says so; anything that still could not be written is told with
  its length.
- **A recording says "Incomplete"** when parts of it could not be written (it said "done"). In fast file mode a piece
  the local model cannot read is skipped and named; the rest of the file is still read.
- **"Continue last" always continues the newest meeting** — a late summary or review of an older meeting no longer
  takes its place.
- **Waiting pieces are joined only when they follow each other** (within 4 seconds, nothing of the other side in
  between): in-person mode never joins different people's sentences into one line, and a line never spans your reply.
- Changing the audio device during a live (Deepgram) meeting no longer writes a sentence twice or shows a false
  "No speech-to-text service" message.
- A live stream that fails no longer writes its last words twice.
- The kept meeting sound starts a new part after a long sleep instead of writing hours of silence (which lost the
  sound after waking).
- Changing a line to "me" stops its answer; changing it to the other person gives a question its answer.

**Live service (Deepgram) and network**
- A **403 from Deepgram** that is a network block (VPN off) is no longer taken for a wrong key: the stream is tried
  again. Broken live streams are tried again every minute for the whole meeting (it stopped after about 10 minutes),
  with one message instead of twelve, and "Live text is back" when it works.
- Changing the speech-to-text service, its key, the meeting language or speaker separation during a meeting moves the
  live streams to the new settings at once.
- Say mode is refused (with the reason) when only a live service could write your words.
- A Windows **PAC setup script** is asked for each service's own address (Deepgram, Hugging Face …), and an answer
  that is not known yet is never kept as "direct".
- Answers and say-it have their own threads: they never wait behind a pile of translations.
- The echo check also waits for the other side's live sentence.

**Security and setup**
- **Keys from before 6.34 are encrypted at once** at the first start (and the backup copy too), not at the next change.
- **Uninstall** with "also delete my settings" deletes only the Data folder (it deleted the whole program folder — a
  problem if it was an existing folder with other files).
- Changing only the address or port of a proxy keeps its saved password (it saved a literal "***").
- A web page (block page) answered instead of a model file is never kept as the model.
- Release notes and Check this computer name MeetingAssistant-Setup.exe.

**Faster in long meetings** (measured with 2000 lines on a slow laptop simulation)
- A change in the transcript no longer makes the browser re-check the whole page (one style rule did that: 1.3 s
  delay per line → about 0.1 s).
- Grouping and drawing only look at the newest lines; the window is told about streamed text about 7 times a second,
  not 16; changing a setting no longer redraws every line; the see-through window builds only the last lines; sound
  levels are sent only when they change; very long meetings are saved every 10 s (every 3 s below 600 lines).

## [6.34]

The open points of the last audit, fixed and checked one by one.

- **Screen reading is never started by the meeting.** When the other side says "look at my screen", a message offers **Read my screen**; the screen is read only when you press it (or F3). The old setting "Read the screen by itself" is gone — a voice in the meeting could start it.
- **API keys are kept encrypted.** The Groq key, the keys of your other services and a proxy password are written to Data\config.json (and its backup) encrypted by Windows for your Windows user (DPAPI). Old files are read as before and encrypted at the next save. Another Windows user or PC cannot read them: then the program says so and asks you to enter them again — and it never overwrites them there, so the folder still works when it is back on your PC. (An older version of the program cannot read the encrypted keys.)
- **Speech to text moves on to the next service.** After a temporary error (connection, server) the sentence goes at once to the next service of your list, instead of retrying the same one for 2 minutes and then dropping it. With only one service it is retried as before.
- **"Continue" after a crash** has the meeting up to about 5 seconds before it (it was up to 20 seconds), and the copy is on the disk before it replaces the last good one.
- **Deepgram:** long silence is no longer sent (it was billed): 2 seconds after speech are still sent (they end the sentence), then nothing until sound comes back; the times of the next sentence stay right. A stream that broke now counts its audio in the usage numbers.
- **A fixed service works again at once:** after you change a service, its key or its address in Setup (for example a wrong address that gave 404), the ones that had failed are tried again in the running meeting (a broken live stream is opened again).
- **Say mode with Deepgram:** your microphone is not sent to the live service while say mode is on (it was sent, only not shown).
- **Windows proxy from a setup script (PAC)** or "Automatically detect settings" is used (Setup › Services shows "from its setup script"). It is looked up in the background, so it never holds the program up.
- **Keys on AltGr keyboards:** Setup › Display › Keys that work from any program: **Ctrl + Alt** (as before), **Ctrl + Alt + Shift**, or **Off**. The see-through window follows too. Every help text names the keys you chose (what was said in the meeting is never changed). Moving the see-through window: its move key, then drag it or use the arrow keys.
- **Meeting reminder:** Teams meetings in a web browser are noticed too, and Setup › Meeting has "also these window titles" for meetings named without "Meeting" or "Call".
- **Very long meetings stay quick:** lines far above the newest 150 are drawn only when you scroll near them (in a 2000-line meeting a change at the end took 70 ms instead of 286 ms).
- The automatic tests now also run on Windows for every change (before, only in the release, where one of them stopped the first try of this release: it expected a fast disk).
- New Windows checks with the real program: keys in the settings file are encrypted and read back after a new start; a PAC proxy set for the Windows user is used. 172 automated tests.

## [6.33]

**The program is now installed like any other program — and starts faster.**

- Download **MeetingAssistant-Setup.exe** and run it. It installs for your user only (no administrator rights, no
  security prompt) in `%LOCALAPPDATA%\Programs\Meeting Assistant`, with a Start menu and a desktop shortcut, and it
  is listed in Settings › Apps for uninstalling.
- **Faster start:** the program is no longer one big file that Windows had to unpack (about 100 MB) into a temporary
  folder at every start; it starts directly from its folder. A single file is also what antivirus programs often
  mistrust; an installed program less so.
- **Updates:** run the new Setup; it closes the program if it is open and installs over it. Your settings, meetings,
  voice print and models (the `Data` folder) stay.
- **Your earlier copy:** on the first start, the settings, saved meetings and voice print of the earlier single-file
  copy are brought over by themselves (found from its desktop shortcut, or on the Desktop / in Downloads / Documents);
  its downloaded models are moved, not copied twice. The earlier copy is not needed any more.
- **Uninstall** (Settings › Apps) removes the program and asks whether to delete your settings and meetings too
  (No keeps them).
- To run it without installing, the release also has a `.zip`: unzip and start `MeetingAssistant.exe`.
- **New check on every change:** on a real Windows machine the installer is run like a user would — install (with an
  earlier copy on the Desktop), first start, update while the program runs, uninstall. The startup, overlay and voice
  checks now run the installed-style program. 159 automated tests.

## [6.32]

**You no longer lose your place between the transcript and the answer.**

- **Every answered question has a number — Q1, Q2, Q3 — on both sides:** on its line in the transcript and above its answer on the right. The line whose answer is shown on the right is lit up (amber), and a question always stands on its own line (it is never merged with the lines around it).
- **Above each answer:** its number, who asked and when, the question and its translation, and **Show it in the transcript**, which brings that line to the middle of the transcript and lights it up. Clicking **Q1** on a line shows its answer. ‹ › between answers now say **Q2**, not 2 / 3.
- **The transcript holds still while you read the answer:** while the mouse is on the answer side, new lines are added below without moving what you see ("Held still while you read the answer"), and a button counts them ("3 new lines"). A few seconds after the mouse leaves, it follows the newest line again.
- **Focus page (F10, or the Focus button):** the transcript is hidden; only the question, its translation, the answer and the coach, larger, plus one strip at the bottom with what is being said right now (with its translation). F10 or Esc goes back. It is remembered for the next start.

157 automated tests.

## [6.31]

**"Learn my voice" has its own window, so you always see what is happening and how it went.**

1. **Before:** what to do (a quiet place, your meeting microphone) and the sentence to read. Nothing starts until you press **Start**.
2. **While it listens:** a red dot, the seconds left, the sentence, your microphone's name and level (it moves when you speak), and **Speech heard** filling up to the 6 seconds it needs. If nothing or very little is heard, it says so at once.
3. **The result:** learned — good, OK or poor — with a short list: speech heard, loudness, background noise, and whether it was the same voice all the time; for each problem, a tip. If it could not learn, the reason and **Try again**. A voice learned before stays learned when a new try fails.
4. **Test my voice:** read the sentence again and it says whether it is you, and how alike (for example "That is you — 86% alike"). Also in Setup › Audio.

**Stop** ends it at any time. If you close the window, a message still tells you the result. The Windows check now also runs Test my voice with the real exe (same voice: you; another voice: not you). 156 automated tests.

## [6.30]

**"Learn my voice" is more reliable and always says how it went.**

- It now uses all the sound of the microphone during the 10 seconds and keeps the parts with speech (by loudness). Before, it used only the "sentences" the microphone sensitivity setting let through, so with a low sensitivity, a quiet microphone or one long sentence it could hear too little and fail.
- A hum or a fan is never learned as your voice.
- When it cannot learn, it says why, in a message that stays on screen: no sound at all from the microphone (often Windows' microphone privacy setting), a very quiet microphone, too little speech, or the voice model could not be downloaded. When it works, a message says so. Every attempt is also written in Setup › Log.
- **A new check on every change:** on a real Windows machine, the new exe downloads the voice model, learns a voice (Windows' own speech voices read sentences, as the machine has no microphone) and tells it from another voice (same voice: 85% alike, other voice: 17%). 155 automated tests.

## [6.29]

**Fixed: the program could stay running, invisible, after its window was closed.** Found by the new Windows check: when the window was closed before its page had finished loading (on a slow computer the first start can take several seconds), the program waited for that page for ever — it never quit, kept its port, and the window process could hang too. Now the program also quits 12 s after its window's process has ended, and the window process ends at the latest 10 s after its window is closed. Also, closing the window in the first moment after it appeared was taken as "the hidden window failed", and a normal window — visible in screen sharing — was opened instead; now it is simply closed. The Windows check now closes the window at once, while it is still loading, and requires the program to quit by itself. 154 automated tests.

## [6.28]

**A new mode: In person — someone in front of you, or a phone on speaker.** At the top there is now a switch with three modes: **Meeting** (Teams, Zoom, Meet: the computer's sound is the other side, the microphone is you), **In person** and **Video** (the subtitle mode of 6.26). In person:

- **Only the microphone is used** — it hears you and the other person (or the phone on speaker). The computer's sound is not used.
- **The program tells the voices apart by their sound.** Press **Learn my voice** once (read one sentence for 10 seconds; it is kept only on this computer, in Data\voiceprint.json, and **Forget my voice** deletes it). Then each line says who said it: **Me**, **Person 1**, **Person 2**… Without learning, hold **Right Ctrl** (or the **Hold while I speak** button) while you speak: those words are yours, and the program learns your voice from them.
- **One click fixes a wrong line:** **Not me** / **This is me** on the line moves it (and translates it if needed); the program learns from the correction.
- What the others say is translated, and suggested answers work as in a meeting. A sentence still being spoken shows **Someone** until it ends and the speaker is known. "Say it in my language" is off in this mode (there is no meeting to speak into).
- The blue bar at the top says which mode you are in and what to do; Start says **Start listening**; the title says **Conversation**.
- The voice model (about 27 MB, the same one used for speakers in recordings) is downloaded the first time you learn your voice.

**The top bar never runs off the window.** On a smaller window (or during a meeting, when Pause, Mark and the meters appear), the Stop button could be pushed out of sight. Now the bar first hides the key hints, then shows the mode switch and some buttons as icons only (their tooltips still say what they do), until everything fits. 152 automated tests.

## [6.27]

**The overlay works with "Hide this window from screen sharing" on.** Checked on a real Windows machine with the released exe: when the main window was hidden from screen sharing, the see-through window opened (and its keys worked) but stayed an empty grey box — in every version back to at least 6.23. The hidden main window and the overlay shared one web storage folder, and the overlay's page could not start in it. The overlay now has its own (Data\.window_overlay). The program also checks that the overlay's page really loaded; if not, it says so instead of showing an empty box.

**The overlay always shows what is happening.** Before: a faint "No question yet" until a question was answered — and with answers turned off (Text + translation), never anything. Now: before the meeting, "Overlay is on" with what to do and its keys; during the meeting, the sentence being said right now (or the last one from the other side) with its translation; when a question is answered, the answer, as before. With answers off it never shows an old answer.

**A new check on every change:** GitHub starts the new exe on a real Windows machine and uses the overlay as a user does — Ctrl+Alt+O, Ctrl+Alt+PageUp, Ctrl+Alt+T, the Overlay button — with screen-sharing hiding on, off, and mixed, and looks at what it shows inside (before a meeting, a line, a question with its answer, subtitles). 148 automated tests.

## [6.26]

**Subtitles is now a real mode for films, videos and audio — not only a different look.** Press **Subtitles** (it turns solid: **Subtitles: on**) and the program works for something playing on this computer instead of a meeting:

- **Only the computer's sound** is heard. Your microphone is not used and what you say is not written (switching during a session reopens the sound at once, without the microphone; switching back takes it again).
- **Only the translation** is shown, in the window and in large letters at the bottom of the overlay. The translator is told the lines are film or video dialogue, so it writes short, natural subtitles.
- Answers, coach, screen reading, notes, marks, "say it in my language", the meeting reminder and the after-meeting summary are **paused**, so Start needs only speech to text and translation. Your choices in Setup › Features are not changed: they work again when you go back. The Features tab says so while subtitle mode is on.
- **You always see which mode you are in:** a blue bar at the top ("Subtitle mode — for a film, video or audio playing on this computer…") with **Show over the video** and **Back to meeting mode**; the Start button says **Start subtitles**; the empty screen gives the three steps; the title says **Subtitles**; the "Me" microphone meter and legend are hidden.

**The buttons of a line never cover its text** (also the "speaking… LIVE" label of a sentence still being spoken). The room is now measured from the buttons that are really shown on each line, so it is right in every mode and with any parts turned off. 146 automated tests.

## [6.25]

**Subtitles: only the translation, like film subtitles.** A new **Subtitles** button (also Setup › Display, and **Ctrl+Alt+T** while the overlay is on) turns it on and off at any time. In the window, each line shows only its translation; a line that is not translated (for example it is already in your language) shows what was said, and the original comes back when the mode is off (it is always kept in the meeting file). The see-through window (overlay) then shows the last two lines in large letters at the bottom instead of the answer, and the sentence still being spoken appears there as soon as its translation comes. To have no suggested answers at all, use Setup › Features › Text + translation.

**Fixed: the buttons of a line no longer cover its text.** On grouped lines (several lines of the same person) the flag, the pen and "Answer this" sat on top of the end of the text — with Persian, on its first words. The text now keeps room for exactly the buttons that are shown. 145 automated tests.

## [6.24]

**Faster start, and the overlay opens at once.** The program is one .exe file, so at every start Windows first unpacks the whole program (about 100 MB since 6.14) into a temporary folder. The hidden window (Hide from screen sharing) and the see-through window (overlay) started the program a second time, and each unpacked everything again. They now use the copy that is already unpacked. Measured on a Windows machine: the window is open after 5.1 s instead of 6.7 s, and the overlay opens in 1.8 s instead of 5.3 s. On a computer with an antivirus that checks every unpacked file, the gain is larger. The program still quits cleanly and removes its temporary folder.

**Model messages corrected.** The 6.23 messages pointed to "Setup › Audio", which has no model setting: both model boxes are in **Setup › Services** (**Local model** for speech to text, **Local AI model** for translation and answers). And a Whisper model in `.gguf` form cannot be used at all: the speech engine in the program (whisper.cpp) reads only `ggml-….bin` files, so 6.23 was wrong to accept it. It is now refused with a clear message: download a speech model from the list in Setup › Services › Local model instead.

**A new check on every change:** GitHub now starts the new exe and the last release on a real Windows machine and compares how fast each starts, opens the overlay, and quits. 144 automated tests.

## [6.23]

**A clear message when a model is in the wrong place, and .gguf speech models now work.** A downloaded Whisper model (a `.gguf` file) put in **Local AI model** failed with the unhelpful *"Failed to load model from file"*. That box is for a chat model (translation and answers), such as gemma3-4b; a Whisper model is for speech to text. Now the program reads what is inside the `.gguf` file and knows which kind it is: a Whisper model placed under Local AI model is refused with a message pointing to **Setup › Audio**, and a chat model placed under speech to text is pointed back to **Local AI model**. The speech-to-text box also accepts a Whisper model in `.gguf` form now, not only the older `ggml-….bin` files. 143 automated tests.

## [6.22]

**No translation for a meeting in your own language.** When the meeting language (Setup › Meeting) is only your own language (Setup › Meeting › My language), nothing is translated any more — also not the live translation shown while someone is still speaking, which before was still sent (it used the service's limits for nothing and could show the same sentence twice). Finished lines in your language were already left untranslated. To turn translation off completely, use Setup › Features › Translation. 142 automated tests.

## [6.21]

**"Test it now" fixed.** The **Test it now** button for "Hide from screen sharing" said *"The hidden window could not be found"* even when the window was open and really hidden. The exe (and the Python version started from `venv`) runs the hidden window in a second, inner process, and the test was looking for the window in the outer one, which has no window. The hidden window now reports which process it really is, and the test looks there. Hiding itself was not affected — only the test. 141 automated tests.

## [6.20]

**A test fixed, nothing in the program changed.** One of the 141 automated tests for "Hide from screen sharing" wrongly assumed the Windows version number is always 0 (true only when the test runs outside Windows). On the GitHub check that runs on a real Windows machine, the version number is real (for example 26100), so the test failed there even though the program itself was correct. The test now checks the real number on Windows and the placeholder number everywhere else. 141 automated tests.

## [6.19]

**Eight new helpers for meetings.** Each one has its own switch in Setup › Features.

- **Say it in my language (F6).** Press F6 (or Ctrl+Alt+J from any program, during a meeting), mute yourself in Teams or Zoom, and speak in your own language. Your words are not written in the transcript; a card shows the sentence to say in the meeting language, with its meaning. F6 again turns it off.
- **Mark a moment (F7).** F7 (or Ctrl+Alt+K) marks the newest line as important; the flag next to any line marks or unmarks it. Marked lines are in the summary, the meeting file, Word, text and PDF export, with ★.
- **My notes.** A notes box under the answer panel, saved while you type. After the meeting **Make full notes** (or Tools › Full notes) completes your notes from the transcript.
- **Decisions and action items** in the summary (who — what — by when), and **Copy as message**: the summary as plain text for an email, Teams or Slack (without the interview questions).
- **Technical words from the job advert and the CV**: Setup › Meeting › **Fill from job advert and CV** adds the new ones to the list.
- **Meeting reminder**: when a Zoom, Teams or Google Meet meeting window opens, a message offers **Start** (once; only the window titles are read).
- **Speaker names**: click "Person 1" on a line and type a name (for example Interviewer or John); every line, the summary and the export use it.
- **How did I do?** lists the filler words you used ("um", "you know", "like," …) per minute and says if your pace was slow, easy to follow or fast.
- Someone who used the program without the answers service (answers and "after the meeting" off) keeps it that way: the two new parts that need it start off.
- **Hide from screen sharing — now honest and checkable.** The program reads the real Windows version (RtlGetVersion); on Windows older than version 2004, where the window can only be shown as a black box, it says so in advance instead of surprising you mid-meeting, and offers the three choices (keep it, turn it off, or share a single window). A **Test it now** button checks on your own computer whether the window is really invisible, a black box, or visible — by capturing it the way a screen share would and comparing. The overlay reports the black-box case too. (A phone photo of the screen or a hardware capture card can still show it — this is a Windows limit, not something any program can remove.)
- 141 automated tests.

## [6.18]

**Use only what you need: Setup › Features.** Eight switches, one per part of the program:

- **Translation**, **Suggested answers**, **Coach**, **Overlay**, **Screen reading**, **Interview prep** (job advert, practice), **After the meeting** (summary, How did I do?), **Files and links**. Speech to text is always on.
- A part that is off is **hidden** (its buttons, its menu items, its panel — with answers and coach off, the transcript takes the whole width), **sends nothing**, and **needs no service**: Start only asks for the services of the parts that are on.
- Three ready choices: **Text only**, **Text + translation**, **Full interview help** (everything, as before — the default).
- Under each switch: which service it uses, or "Needs a service for …" with a **Set it up** button. A key for a part that is off (F2, F3, F4, Ctrl+Alt+O …) says "… is turned off. Turn it on in Setup › Features." Turning the overlay off closes it.
- Services shows a task only the switched-off parts need as "not used".
- 128 automated tests.

## [6.17]

A full independent check of the whole program (seven reviewers: threads, error paths, security, network, the window, settings and build, and the look and the buttons), and the fixes.

- **The local model never runs twice in memory.** A whisper.cpp model that was replaced or turned off could start itself again in the background; now it stays closed. A whisper.cpp model that takes too long is started afresh (it no longer makes every next sentence wait). Stop on a recording ends a long whisper.cpp step at once.
- **Stop on a recording**: ffmpeg is always ended (also when Stop is pressed in the first seconds), and no time is spent on the speaker step after Stop. A short problem in fast file mode is tried again (up to 3 times) instead of ending the recording; if a recording stops on an error, the lines already written are kept and saved.
- **Downloads** (models, Vosk, NVIDIA): a blocked site always gets the advice "needs a VPN or proxy"; the useful error (for example "start your VPN") is shown instead of the last one; a part of a file that does not fit is never stitched on; the Vosk engine file is checked with its SHA-256; a web page saved instead of a model is recognised.
- **Links**: "too many requests / busy" is no longer reported as "video removed"; the link box is off when this copy cannot download links; the address is kept out of the log after the "?".
- **The window**: a setting changed during a meeting is never undone by a message from an earlier change; a line still playing stops when a meeting starts; the screen is redrawn when an unfinished line is removed; the first second before the program answers shows a spinner, not "undefined"; the file window starts clean; Setup › Services shows Test all parts, Check this computer and New models, and the rest under **More checks**; the Local model card is shorter (one Speed choice, Test, then Open models folder / Delete).
- **Words**: "Tell the people apart" and **Person 1, Person 2** in recordings too (as in meetings); the Vosk warning has a one-click **Download the … Vosk model** button; the health check marks what needs action and gives NVIDIA advice that matches the NVIDIA box.
- **Settings**: if config.json is missing, the backup is used and the message says "missing" (to start fresh, delete both files). The proxy password is never sent to the window.
- **Security**: deleting a model never touches a network path; network paths written with mixed slashes are recognised.
- **Build**: build_exe.bat and install.bat now add onnxruntime and yt-dlp too (optional); the release warns when a part is missing.
- The guides use the real button names (**Use Groq as a backup**, **Test**).
- 126 automated tests.

## [6.16]

**NVIDIA graphics card with one button.** When the computer has an NVIDIA card, Setup › Services › Local model shows **Use the NVIDIA graphics card**.

- One download, about 560 MB, only when you press it: NVIDIA's official cuBLAS files from pypi.org, checked with their SHA-256. Only the two files the engine needs are kept. Nothing else to install (no CUDA Toolkit).
- Then the local model loads on the graphics card by itself: several times faster, and the larger, more accurate models become usable. If the card cannot be used, the model runs on the processor and the status line says why (driver too old, too little graphics memory, card too old).
- The download continues after a break, can be stopped, and can be removed again (**Remove NVIDIA support**).
- The local model engine is now always CTranslate2 4.6.3 or newer (it needs only cuBLAS, not cuDNN).
- 124 automated tests.
- Also in this version if you skipped 6.15: the very light Vosk models (see 6.15 below).

## [6.15]

**A very light local model (Vosk), as a choice.** For weak computers, or when the internet is bad.

- Setup › Services › Local model › the download list has a new group, **Vosk**: English, German, French, Spanish, Italian, Dutch, Russian, Turkish and Persian, each about 35–55 MB.
- The first time, the Vosk engine (about 15 MB, from github.com) is downloaded with the model. **The program file does not get bigger.**
- Vosk is very fast on any processor (in the test: 11 seconds of speech in about 1.5 seconds, with no graphics card), but it is less accurate than Whisper, writes no punctuation, and understands only the one language of its model. The status line says so when the meeting has other languages.
- It works for live meetings, for recorded files and for links.
- The models come from alphacephei.com (the makers of Vosk); from Iran a VPN may be needed.
- 122 automated tests.


## [6.14]

Six ideas from the open-source program Buzz, built into this program.

- **Recorded files are much faster with the local model.** When a file is transcribed with the local model (faster-whisper), the program skips the silent parts and works on many pieces at once (batched mode), so it is several times faster, most of all on an NVIDIA graphics card. The language is found once for the whole file.
- **Who said what in a recording.** In the "Transcribe a file…" window choose **Separate the speakers** (or the number of people). After the text is ready, each line is labelled Speaker 1, Speaker 2 … The voice model (27 MB) is downloaded the first time.
- **whisper.cpp engine for Intel and AMD graphics.** Three new models in Setup › Services › Local model: cpp-base, cpp-small and cpp-large-v3-turbo. They run on any graphics card that supports Vulkan (Intel Iris / Arc, AMD Radeon, NVIDIA) and on the processor otherwise. A ggml-….bin file you downloaded yourself can be chosen too.
- **Better subtitles (.srt / .vtt).** A long sentence becomes several short subtitles: at most two lines of 42 characters and 7 seconds each; the translation is cut in the same places, at a comma when there is one. The speaker name is shown only when there is more than one speaker.
- **A link to text.** Paste a YouTube link (or any page with audio or video) in the "Transcribe a file…" window and press **Transcribe the link**. It is downloaded into the "downloads" folder, then transcribed and translated like a file. Needs ffmpeg (the window tells you how to install it).
- **Hear a line again.** Setup › Audio › **Keep the sound of meetings** (off by default) keeps the sound next to the meeting file. After the meeting (and for every recorded file) the ▶ button on a line plays exactly that part.
- Fixes from an independent review of these parts: very long words (links) no longer stop the subtitle export; subtitles never overlap; a cancelled download no longer shows an error; reopening a recording keeps the speaker names; the sound link expires after an hour; keeping the sound never slows the microphone (it is written by its own thread); while the meeting is paused, silence is kept instead of the sound; a slow whisper.cpp no longer ends a recording with an error (what was read is kept).
- **ffmpeg help everywhere**: opening an m4a / mp4 file (not only a link) without ffmpeg opens a window with the one line to type in cmd (`winget install Gyan.FFmpeg`) and a **Try again** button; ffmpeg installed by winget is found at once, without restarting; Check this computer finds it in every place the program looks and has a **How to install ffmpeg** button. Both guides have the steps.
- **A strict UX review** (three independent reviewers, with screenshots), and the fixes:
  - Speaker 1 / 2 / 3 are shown on every line where the speaker changes (consecutive lines of different people were grouped under the first name).
  - The ▶ button never sits on the text; it is shown only when that meeting really has its sound; a clear message when the sound is missing (file moved, meeting held before the option was on).
  - "Transcribe a file or a link" window: who is speaking first, clearer choices ("Separate the speakers (count them by itself)"), a note that it takes a little longer, the link, then the files. The option is off when this copy cannot separate speakers.
  - The waiting text matches the step (downloading the link / reading / adding speaker names); the bar shows the speaker step's own progress.
  - Stop works at once while a link is being looked at; plain messages for private videos, "not a robot" checks, no connection (with the VPN / proxy place), and "Download stopped.".
  - whisper.cpp: if the graphics card cannot be used, it runs on the processor by itself and says so; Intel / AMD computers are offered cpp-small first; the model list is grouped by engine; a downloaded model is chosen at once.
  - Messages no longer cover the Setup panel; the overlay shows "▼ more · Ctrl+Alt+↓" when the answer continues; a pasted part of a key gets a warning; the Groq help says a VPN is needed from Iran.
- 119 automated tests.

## [6.13.1]

Two small things learned from the open-source program Buzz:

- **The computer stays awake** while a meeting or a recording runs: Windows no longer sleeps or turns the screen off in the middle of a long interview where you only listen (that used to stop the sound capture).
- **Web subtitles (.vtt)** in Export, next to .srt.
- 104 automated tests.

## [6.13]

**New models** (Setup › Services › New models): the program looks in three public lists, with no key needed — models.dev (models sold by OpenAI, Google, Mistral, Groq, xAI, DeepSeek, Azure and many others, with prices and release dates), OpenRouter (hundreds of models behind one key, many of them free) and Hugging Face (new speech-to-text models).

- One line per model, newest first: what it is for (translation and answers, or speech to text), when it came out, every service that sells it with its price per million tokens, or "free", and whether this program can use it there.
- Filters: kind, free / paid, the last 30 days / 3 months / 1 year, only the ones this program can use, and a search box. Models that appeared since your last look are marked NEW; once a day (never during a meeting) the program checks quietly and shows the number on the button.
- After you buy a key: **Add this service** adds it to Setup with the right address (or opens the one you already added), you paste the key and press Test, and then **Use for answers / translation / speech to text** sets that model. Speech to text is offered only where the service really does it in this program (OpenAI, Groq, Mistral); a new local model from Hugging Face opens the local model download.
- The list is kept for 12 hours; if a site cannot be reached, the last list stays usable and the screen says which site did not answer. Links and service addresses from the lists are used only when they are plain https.
- 103 automated tests.

## [6.12]

Easier to read at a glance (a strict review of the screens, the text sizes and the colours by independent reviewers).

- **The answer gets the room.** While an answer is on screen, the coach card shrinks to one status line and the tip; **Details** opens the rest. The question block is smaller (the English question is two lines, click it for all; the Persian meaning stays). On a 1366×768 laptop the answer now starts about 200 pixels higher and fits without scrolling.
- **Start speaking after one glance**: the first sentence of the answer is bold (a long first sentence only up to its first comma); answers are now written so that the first sentence answers the question on its own. The rest is slightly lighter. Lines are at most about 66 characters, so the eyes do not travel across a wide screen.
- **The Persian meaning of the answer** is larger (0.9 of the answer size instead of 0.8).
- **Text sizes**: no information text is smaller than 12 px (keys, badges) or 13 px (hints, chips, times); the coach text is larger; Persian text in the interface uses the Persian font.
- **Colours**: grey hints, green, orange and red texts are darker, so they pass the usual contrast rule; clearer keyboard focus.
- **See-through window**: words never fade below 60% and get a soft shadow, so they stay readable over a bright video; the coach line is larger; in a very small window the English question is hidden and the Persian meaning stays.
- **Small**: the Tools button keeps its name on laptops; the review shows labels and Persian text on separate lines and no empty number tiles; clearer error messages (what to do next); "Answer engine" is now "Answer speed"; the practice note is two short lines.
- 99 automated tests.

## [6.11]

A smarter coach, and room for its words in the see-through window.

- **The coach sees the moment, not only the transcript**: which question is open, how long ago it was asked, whether you have started answering (it listens to your microphone, even before any text exists), how long you have talked, whether they asked again, and the suggested answer already on your screen (so it adds what is missing instead of repeating it).
- **It acts in the situations that matter**, in this order: you are silent after a question (about 7 s, or 14 s when an answer is already shown) - it gives a first sentence to start with, once per question; you contradicted yourself - an alert; you talk too long - a closing sentence; they asked again - what to give this time; known kinds of questions (pay, weakness, why are you leaving, why us, a career gap, start date or visa, tell me about yourself, your questions for us, closing) - the move an expert would make.
- **It looks right after a real question** (not only every 45 s), never more than once every 25 s, and always after the suggested answer is written, so it does not compete with the answers for the free limits. In a class or a work meeting it never says "you are stuck".
- **Help (Ask coach, Ctrl+Alt+H)** gets the same picture: if you did not understand the question it explains it and gives a clarifying question; if you do not know the answer it gives an honest bridge; then the exact words to say.
- **See-through window**: the coach text is never cut any more. The coach line takes up to 45% of the window (65% while help is shown) and scrolls; Ctrl+Alt+Up/Down scroll the coach text first and then the answer. Help stays on screen for 75 s.
- 99 automated tests.

## [6.10.2]

The coach now gives the exact words to say. Its tip stays short and in your language; when the tip is about saying something, a separate line shows the sentence in the language of the meeting (for example English), also in the see-through window. Help from the coach (Ctrl+Alt+H or Ask coach) does the same: advice first, then the sentence to speak. 97 automated tests.

## [6.10.1]

Small hardening from a checklist review: the sound buffer of a microphone or of the computer sound is capped, so a stuck reader can never grow the memory without end. Nothing else changes.

## [6.10]

A full independent audit, a health check button, and a real Windows check of the overlay.

- **Check this computer** (Setup › Services): looks at Windows version, WebView2, the overlay keys, microphone and computer sound, services, proxy and ffmpeg, and says in plain words what is wrong. **Try the overlay (5 s)** opens the see-through window for a few seconds and reports whether it opened, how fast, and whether it is hidden from screen sharing. **Copy the report** puts the result on the clipboard.
- **Overlay**: the window now uses real pixels at 125% / 150% screen scaling (positions and sizes no longer disagree), works on more than one monitor, closes by itself if the program ends or crashes, starts faster (the helper no longer tidies files or writes a second log), and the hotkeys never repeat while held.
- **Speed**: a page with thousands of lines is built about 4 times faster after a reconnect or a resumed meeting, and streaming text no longer re-checks the whole page for every word. Live word-by-word translation never uses up a model's rate limit any more (it waits its turn), so real translations and answers are not blocked by previews. An empty reply from a model makes the next model try.
- **Safer**: a meeting file that cannot be saved now shows a message (and another when it works again); a strange character can no longer lose the file; a Deepgram live stream is closed when Start fails; an API key pasted with hidden characters or quotes is cleaned; a failed key save is shown; the same page error is reported once a minute.
- **Small**: the see-through window keeps `?overlay=1` on reload; selecting text in a window and releasing the mouse outside no longer closes it; the desktop shortcut works with Persian folder names.
- New in the project: `TESTING.md` (what is tested how, and what only a real Windows machine can confirm) and a GitHub check that really opens the overlay on Windows (`.github/workflows/windows-check.yml`). 96 automated tests.

## [6.9.1]

Fix: the see-through window could not be moved with the mouse in move mode (Ctrl+Alt+M). Now the program follows the mouse itself: hold the left button and drag to move, hold the right button and drag to resize. The keys (Ctrl+Alt+Shift + arrows, Home / End) still work.

## [6.9]

Practice interview, job-ad preparation, scores in the review. Everything is an option; nothing that worked before changes.

- **Practice interview** (Tools › Practice interview): the coach asks questions one by one (general, behavioural, technical, English level test, or your weak spots again). You type or speak the answer; you get scores (clarity, structure, depth, proof, and language for the English test), the real numbers (seconds, words, pace), tips, a stronger answer and the follow-up an interviewer would ask. Weak questions are saved and can be re-drilled. Suggested answers and the coach stay quiet while you practise.
- **Prepare for the job** (Tools › Prepare for the job): paste the job advert in Setup (or here) and get what they look for and likely questions. The advert is also used for answers and by the coach (capped at 8000 characters).
- **Scores in the review** (Setup › Review, option "Scores in the review", on by default): after the written review, one small extra request gives clarity, structure, depth, proof and follow-up as bars, with the most useful fixes. Needs at least 4 lines.
- **Read the screen by itself** (option, off by default): when they say "look at this code" or "on my screen", the screen is read after the picture delay.
- **Overlay keys**: Ctrl+Alt+S read the screen, Ctrl+Alt+A answer now, Ctrl+Alt+H ask the coach; the screen result and coach help show inside the overlay. These keys are taken only while the overlay is on.
- Longer time limits for the slow requests, a practice window left open never keeps a real meeting quiet, and several small robustness fixes. 93 automated tests.

## [6.8.1]

Fix: an automatic test opened a real window on Windows and failed the release check. No change for users; everything in 6.8 is included.

## [6.8]

The see-through answer window (Overlay) is now quiet, movable and hidden from screen sharing.

- **Almost no extra text**: only what they said, its translation, the answer and its meaning, and one short line from the coach (the time you have used and the tip, or an alert). Soft grey-blue colours, easy to read but not loud.
- **Hidden from screen sharing** (Setup › Display, on by default): the window is now opened by a small helper of the program, so Windows can hide it from a shared screen. If the helper cannot start, a simpler window opens and a message says it cannot be hidden.
- **Adjustable**: how see-through the window is and how strong the words are (Setup › Display); Ctrl+Alt+PageUp / PageDown change it while it is on.
- **Movable**: Ctrl+Alt+M = move mode (drag with the mouse, press again to lock), or Ctrl+Alt+Shift + arrows; Ctrl+Alt+Shift+Home / End = bigger / smaller. The place is remembered.
- Everything below it still works with the mouse and keyboard as if it were not there. 83 automated tests.

## [6.7]

A see-through answer window, and more kinds of meetings.

- **See-through answer window (Overlay)**: one button (or the key **Ctrl+Alt+O**, which works from any program) minimizes the program and shows a rectangle that stays on top of everything and shows only what they said (with its translation) and the answer to say. It is see-through, and the mouse and keyboard work on the program below it as if it were not there. Press the same key again to come back to the normal window. While it is on: Ctrl+Alt+Up/Down scroll a long answer, Ctrl+Alt+Left/Right show an earlier or newer answer. Setup › Display: how see-through it is, and top or bottom of the screen. It is an Edge window, so screen sharing can see it.
- **New meeting type "Language or oral exam (IELTS, TOEFL, level test)"**: answers are made for speaking a test at the level you set in Answer style (B2 if empty): answer first, then a reason and a short example, linking phrases, and a simple frame for "Describe..." talks. The coach watches length and fluency, and the review judges fluency, structure, vocabulary and grammar clues.
- **New meeting type "Client, sales or negotiation call"**: short confident answers, objections, prices, deadlines, next steps.
- New question kind "Describe / talk" (for example "Describe a place you like", "You should say...") with a 1-2 minute guide. Test phrases such as "I'd like you to talk about...", "Do you agree or disagree", "cue card" are answered.
- 83 automated tests.

## [6.6]

A real coach next to you: it knows the kind of question, how long to speak, what you said before, and it helps until the last minute.

- **Kind of question and how to answer it**: the card shows the kind (introduction, salary, behavioural, coding, design, troubleshooting, experience, concept, opinion, yes/no, your questions to them ...), one line on how to answer that kind, and a time guide with a bar that fills while you speak, so you know when to stop.
- **Your reply is checked** after you speak, from the transcript only: too long, too short, no example or number, too fast, too many soft words ("maybe", "I think"), or good. Only the lines between this question and the next one count. For non-English replies only the length and speed are judged.
- **The coach remembers**: facts you said (so you do not contradict yourself), topics, promises and to-dos, people, what went well, what is still open. It warns you when you contradict something you said earlier. Notes are saved with the meeting and come back when you resume it. Open them from the tools menu, "Coach notes".
- **Preparation at Start**: from your CV and the meeting text, a short card with key messages, strengths to show, risks, and questions to ask them.
- **F4 = ask the coach** ("what should I do or say now?"), or click "Ask coach" and type your own question. Only one request runs at a time.
- **It fits the meeting type**: an interview coach, a work-meeting coach (decisions, action items), or a lecture coach.
- The review after the meeting uses the coach notes and the repeated questions.
- Cost care: about one small request every 45 seconds, only when idle; it uses one model of its own. If your main model is the local one, the coach and its background text stay on the local model.
- Fixes found by an independent review: better question-type rules (for example "Have you ever used Terraform?" is an experience question, not a story question), German questions, a stale check is never shown for a new question, notes are merged instead of replaced, the "None" alert is ignored, F4 with Alt or Ctrl does nothing, the notes window keeps its scroll position, and a small window keeps room for the answer.
- 81 automated tests.

## [6.5]

The program now knows what is happening in the interview.

- **Interview situation card** above the suggested answer: what is happening now (they are asking / you are answering with a timer / the answer is being written / your turn), the stage of the interview (introduction, technical, behavioural, coding, ...), the topic, how demanding the questions are (level 1-5 with an arrow up or down), a "Going well / Steady / Needs care" sign, and one short tip in your language.
- **A question asked again is noticed.** If the other side asks the same question again after you answered, the transcript shows "Asked again", and the new suggested answer is written to fix what was probably missing: it sees the earlier suggestion and what you actually said, and starts with the direct answer and one example. A question asked again is never skipped.
- The situation analysis is one small request about every 30 seconds, only when the program is idle, and it uses its own model so it does not take the limits of the answers. Turn it off in Setup, Meeting, "Interview situation card".
- 72 automated tests.

## [6.4]

Made for an interview where you only press Start.

- **One answer per question**: a question spoken in pieces (short pauses) is answered once, from all its pieces. A line that ends with "?" is answered almost at once; others wait about one second for the rest.
- **Free limits are kept for real questions**: statements (a company introduction, thanks, small talk) are not sent to the AI. Requests such as "Tell me about yourself" or "Walk me through..." are always answered. "Answer this" and F2 still work for any line.
- **Old questions are not answered late**: after a network break, lines that arrive very late, or a question you have already answered yourself, are skipped.
- **Answers retry by themselves** (twice) after a short network or service problem, instead of failing at once.
- **Live text (Deepgram) reconnects by itself** after a network break or sleep, and the audio is reopened after the PC wakes up or a reader stops.
- **Check before Start**: the program tests the services and the key first. A wrong key, no internet or a missing computer-sound device is reported before the interview begins; pressing Start again starts anyway.
- **Mentioning the screen** ("look at this code", "on the screen") shows a hint to press F3.
- A new answer opens at its top, not in the middle of the previous one.
- 67 automated tests.

## [6.3.1]

- **You are speaking, a new question arrives**: the answer you are reading stays on screen. A yellow bar "New question" shows the new question; when you stop speaking (about 2.5 seconds of quiet) the new answer comes up by itself, or click the bar to see it at once.

## [6.3]

- **Hands-free answers**: the answer panel follows the newest question by itself (no click on "Show suggested answer"). Ctrl+Left / Ctrl+Right move between answers, Ctrl+Up / Ctrl+Down scroll a long answer, and a "2 / 5" counter shows where you are.
- **Microphone sensitivity now works**: the lowest settings ignore small sounds, clicks and coughs; the change also applies to Deepgram live text. A red line in the audio test shows the limit.
- **Microphone volume** slider (25-300 %) in Setup, Audio.
- 60 automated tests.

## [6.2.1]

Same as 6.2 plus the last fixes: the conversation view while you answer (turns grouped, your own lines in a different colour, a "They said" bar), the exe build fix, and the Windows test fix. This release exists because the tag v6.2 had already been published.

## [6.2]

New tools. Nothing that worked before changes; every new part is optional and off until you use it.

- **About you from a file**: in Setup, Answers, choose "Use a file (CV)" and pick your CV (`.txt`, `.md`, `.docx`, `.pdf`);
  or keep writing the About text yourself. The file is read again when it changes.
- **Ready-made modes** (Setup, Meeting, "Type of meeting"): General, Technical interview, HR / behavioural interview, Work meeting, Lecture / class. A mode only fills in a suggested
  style; you can still change every setting.
- **Glossary** (Setup, Meeting): technical words (OSPF, RMAN, kubectl). They help speech recognition (Whisper prompt,
  Deepgram keywords) and the spelling of capital / digit words in the transcript, translations and answers.
- **Speaker separation** (Deepgram live): several people on the computer's sound become "Person 1", "Person 2".
- **Tools menu** in the meeting window:
  - "How did I do?": talking time, speed, filler words and an AI review, saved in the meeting file.
  - "Help me say": type what you mean in your own words and get a good sentence in the meeting language.
  - "Read my screen": sends a picture of the screen to a picture-reading model (needs a model that can read pictures).
  - "Search past meetings": choose how far back (7 days to all time), optionally ask the AI a question about them.
  - "Export": Word (`.docx`), subtitles (`.srt`), text, JSON, PDF (print), or copy the summary.
- **Hide from screen sharing** (Setup, Display): the window is drawn black / invisible to screen sharing.
  Needs the optional `pywebview` package (WebView2); the program shows a red "NOT hidden" mark when it could not do it.
  **Warning:** some companies forbid using an assistant in interviews. You are responsible for following their rules.
- **Easier to follow while you answer**: lines of the same person that follow each other are grouped as one turn (the
  name is shown once), your own lines have a colour of their own, and when your new lines push the other side's last
  question out of view, a bar at the top of the transcript keeps showing what they said (with its translation).
  Press the bar to read all of it, press again to jump to the line, or close it with the cross.
- **Check models** (Setup, Services): asks every service which models it has now and shows only the ones that exist and
  are not marked old (speech to text, translation and answers, picture reading). It tells you which of your chosen models
  is gone and what to try instead. Groq's built-in choices are checked while you work; if they disappear, current Groq
  models are used instead.
- **Find more models** (Setup, Services, Local model and Local AI model): searches Hugging Face for speech-to-text
  (faster-whisper) and chat (.gguf) models, most used or newest. Every model shows its download size, the memory and
  processor it needs, and whether it fits this computer's memory. The built-in download lists show the same facts.
- **Reading the screen** picks its model from what the service says about its models (input types, capabilities);
  you can still type your own. A model name typed for one service is no longer sent to another.
- Build: the exe build no longer excludes `distutils` (it broke the build when the hidden-window support was included).
- Build and tests: `pypdf` is in the requirements; `pywebview` is installed by the build scripts when available; 56 automated tests.

## [6.1]

Fixes only, from a full independent code review (eight separate reviewers, then a second review of the fixes).
Nothing changes in how the program is used.

- "Continue last meeting" could miss the last lines, answers or the summary when the meeting ended right after a
  regular save; the final save now always writes it.
- Live service (Deepgram): speech the service never answered is sent to the next service instead of being lost;
  audio still queued at Stop is sent before closing; a failed connection is closed properly.
- Settings: a settings file that could not be read at start is never overwritten with defaults; odd values
  (text instead of numbers or yes/no, huge numbers, a version written as text) are corrected instead of resetting
  everything; a failed save leaves no half-written file.
- Services: a 403 that is not about the key no longer marks the key as wrong; wait times from the service are
  limited (an odd header can no longer park a model for hours); "no credit" is recognised.
- Downloads: a wrong piece sent by the site is not stitched onto the file.
- Security: the window page and its live updates need the window's key; the page cannot be embedded in other
  sites; proxy passwords with unusual characters are hidden; network folders are not opened.
- Window: settings typed while a save was running are kept; failed saves show a message; a removed service
  cannot come back through a late save; no double action from a held function key.
- Quitting waits for the last translations; a free-plan request of a dropped sentence is given back; many smaller
  race conditions and error paths.
- Build and tests: the build checks that every engine really imports; release notes must exist before a release;
  more automated tests.

## [6.0]

- **Local AI model for translation and answers** (Setup › Services › Local AI model): download a model inside the
  program (Gemma 3 4B recommended, Qwen 2.5 1.5B / 3B, Gemma 3 12B) or choose any `.gguf` chat model, then use it
  for translation, answers or both — no internet, no key, no limits. Runs with llama.cpp; the engine is optional
  (the program works without it). Speech to text can already run locally, so the whole program can now work offline.
- The window's key is no longer handed out to anyone who asks for the page: the program opens its window with the
  key, a reload uses a cookie, and the key is not in the address or in the live-updates address any more. A window
  left over from an earlier start shows "This window is out of date".
- Install and build scripts no longer tell everyone to turn on a VPN.
- Fixes from a fourth code review: rejected requests close their connection (no mixed-up follow-up request);
  free-plan requests of sentences that are dropped are given back; a superseded model load stops before reading the
  file; live-service callbacks can no longer break the connection; "NO REPLY" variants are recognised; rows no
  longer stay on "writing…" after Stop; a stream that dies in callback mode is reopened; odd rate-limit headers,
  sample rate 0, 416 with unknown size, and more.
- Suggestions adopted: build options in one place (`tools/build.py`, used by `build_exe.bat` and GitHub),
  proxy test only probes local proxies, proxy passwords never reach the window, API-level tests, at most three
  damaged-settings backups kept, quicker retry after a connection hiccup.

## [5.9]

- **Version shown** in the status bar, in Setup and in the window title.
- **Choosing a model folder or a recording** now opens a browser inside the window (the Windows dialog often opened
  behind the program). Model folders are marked; quick places for Models, Downloads, Desktop and drives.
- **Credit & limits** (Setup › Services): shows what is left with each service — the real balance for Deepgram and
  OpenRouter, the free-plan limits for Groq (requests today, tokens this minute) and for services that report them,
  with a link to the service's account page otherwise.
- Proxies with a user name and password now work for live speech (HTTP CONNECT and SOCKS5); passwords are hidden
  on screen and in the log.
- Fixes from a third code review: live service that stops answering without closing is detected after 25 s and
  the program falls back; a live stream is retried after a device change; quota is refunded by handle (exact
  request), also for previews and for the language retry; model switching waits for a running transcription;
  broken requests to the local server are answered with 400 instead of being run; the answer panel shows when an
  answer failed; settings that could not be saved are retried; quitting mid-meeting waits for the last sentences;
  log writing moved off the audio and speech threads; a dozen smaller race conditions and edge cases.
- Project: GitHub Actions for tests and for building the exe and the release, `requirements-test.txt`,
  Python version check in `install.bat` / `build_exe.bat`, more tests.

## [5.8]

- **Continue last meeting** (Shift+F9): go on with the same transcript and meeting file, also after a restart.
- Answers remember the last 10 questions answered in the meeting and stay consistent when a question is repeated.
- Stricter answer rules: personal facts only from "About you" (placeholders otherwise), no guessed technical details.
- "What is this meeting about?" can hold a long text (only its first line guides speech recognition).
- English user guide; automated tests.
- Fixes: pausing a live (Deepgram) stream no longer sends queued audio; falls back to the local model when the live
  service fails; quota not charged for requests that never arrived; 413 for oversized requests; and more.

## [5.7]

- **Languages are selectable**: meeting languages (1–6 of 34), your language for translations, explanations and
  the summary, and the language of suggested answers. Right-to-left languages are shown right-to-left.
- README, license and `.gitignore` for publishing.
- Fixes from a code review: thread-safe Groq quota, no permanent downgrade after one refused transcription request,
  local model wait limited to 3 minutes, download recovery, engine threads released after each meeting, and more.

## [5.6]

- Everything the program writes lives in one `Data` folder next to it; older files are moved there automatically.
- Your own lines are translated by default.

## [5.5]

- Speed (Windows no longer slows the program down as a background process; faster local model), stability (device
  changes, microphone reopen, 2-minute network outages, window crash recovery, settings backup, single instance)
  and a clearer window.

## [5.4] and earlier

- 5.4: reorganised Services, Groq optional, faster local model, clear log.
- 5.3: calmer live text, explain / answer selected words, edit a line, pause, summary, transcribe recordings.
- 5.2: local speech-to-text model (faster-whisper), downloadable inside the program.
- 5.1: per-service capability tests, live vs. preview modes, usage counters.
- 5.0: new window and services.
