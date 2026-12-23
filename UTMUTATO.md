# Scaryvids: how one daily video is made

**Every video is a YouTube Short:** vertical 9:16 (1080x1920) and always under 3 minutes, with #shorts in the description. Keep faces and subtitles out of the bottom 350 px and the right 120 px where possible, because the Shorts buttons cover them.

Original Hungarian horror stories as 2D cartoons: 1080x1920, 30 fps, 60-110 s, Hungarian narration, burnt-in subtitles, music and effects.
The reference for quality and style is `studio/mintak/osztalykep` (use this as the base). `studio/mintak/lift` has a lift, corridor, night street and a running character.

## 0. Growth rules (the owner's growth plan, 2026-12-23)
- Aim for 60-75 s. The first frame already shows the anomaly (no title card); the first spoken line has at most 8 words.
- Something new happens about every 10 s. The ending leads back to the opening, so a replay makes sense.
- Last image: a question to the viewer plus the on-screen text "Iratkozz fel, holnap új történet jön." It must be readable and stay inside the safe area.
- Do not use the same structure or type of ending as the previous video (YouTube does not pay for templated content). Use the owner's own ideas first when there are any.
- Sundays (Europe/Budapest): read views, likes and comments of all videos on the channel, and add a 3-line plain summary to the message: best story, weakest story, one thing to change. Ask the owner for a screenshot of the viewed/swiped figure.
- Voices: the copies that setup.sh downloads are the OLD versions (MODEL_CARD says "Finetuned from U.S. English lessac voice") and do not qualify for commercial use. The versions retrained in late 2026 on huggingface.co/rhasspy/piper-voices do (imre: rdh base; anna, berta: hifi_tts_92 base, credit Hi-Fi TTS, CC BY 4.0, in the description). Switch once that site is reachable; check the MODEL_CARD.

### Homályvár (the shared town, the owner's decision)
- Every story takes place in Homályvár, an invented small Hungarian town that is always a little foggy. Name it once, in speech or on a sign. The place inside the town is new every time.
- Each story stands alone: a first-time viewer must understand everything.
- Hide one small visual nod to an earlier story in each video (a poster, a name on a doorbell, a photo on a wall). Do not explain it.
- Fixed so far: the primary school with the class photo of 25 (Az osztálykép; Bence now lives in Dóri's place, Dóri is in the photo). The six-storey block with a seventh floor (A hetedik emelet; not published, so do not rely on it).
- Add each new place and lasting fact to this list in one line.

## 1. Story
- Read SZTORIK.md. Never repeat a premise, twist, monster type or main location from there.
- Structure: a hook in the first sentence, one simple eerie rule or anomaly, 3-4 steps that each get closer, a twist that turns the opening around, and a last image or question aimed at the viewer.
- 20-28 short spoken lines, 130-170 words, natural Hungarian. 2-3 characters. Vary heroes, places inside Homályvár and seasons.
- Original only: no known characters, films or creepypastas, no real people. No gore, no suicide or self-harm, no sexual content, no harm shown in detail.

## 2. Build (in a work folder outside the repo)
1. `bash studio/setup.sh /home/claude/munka`, then copy the five .py files of `studio/mintak/osztalykep` there.
2. `hangok.py`: replace the list L with the new lines. Voices: imre = narrator, anna = child, berta = woman; pitched imre = eerie boy. Run it in the background (5-6 minutes): it makes several takes and keeps the clearest. Reword lines that score under 0.85.
3. `seq.py`: scene order and pauses. All timing derives from the recorded lines.
4. `an.py`: reuse hd / body / person / mom / limb / glow / caps; write new styles (ST), places and scene functions. New scenes and props for every story, not only new text. Characters must move, blink and lip-sync (talk()).
5. `python3 an.py t t.jpg SCENE:seconds ...` draws a contact sheet (at least one frame per scene). LOOK at it and fix cropped figures, hidden faces, hands, overlapping text.
6. `aud.py`: music, ambience and effects timed to the new scenes.
7. `python3 an.py full` takes about 5-8 minutes: run it in the background and wait. Then join:
   `ffmpeg -y -f concat -i l.txt -i a.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart Cim_ekezet_nelkul.mp4`
8. Check: ffprobe (1080x1920, both streams, equal length), look at about 16 frames of the finished file.

## 3. Upload
1. `bash studio/kozzetesz.sh /home/claude/munka/Cim.mp4` prints the public URL. Check it answers 200 with the right size.
2. Zapier, YouTube (`YouTubeV4CLIAPI`), action `upload_video`: title `<Cím> | Animált rémtörténet`, a 1-2 sentence teaser + `#shorts #rémtörténet #animáció #horror`, video = the URL, category_id 1, made_for_kids false, default_language hu, default_audio_language hu, notify_subscribers false, and the privacy_status that the scheduled task states.
3. Upload once only. If the result is unclear, look for the video on the channel before trying again.
4. Add a row to SZTORIK.md (date, title, premise and twist, video id, status), commit to main and push.
