# How to make an episode
1. `studio/make.sh setup`
2. Read `studio/PUBLISHED.md` and never reuse a title, setting, twist or opening from it.
3. Create `studio/stories/SLUG/story.py` and `scenes.py`. Use `stories/la-chambre-neuf` as the format example only: write a new story and draw new scenes for every episode.
4. `studio/make.sh draft SLUG`, then LOOK at every `stills*.jpg`. Fix stray shapes, unreadable captions, colours that clip, and pictures that do not match the lines being read.
5. `studio/make.sh render SLUG` (about 4 minutes; run in the foreground with a 10-minute limit). It must print `CHECKS PASSED`.
6. `studio/publish_file.sh SLUG` prints the public link of the file.

## Story
- Original, first person, 750-950 words of French, 6-9 scenes, 5-10 minutes (the draft step fails outside that). The narrator's voice is female: write a female narrator.
- Atmosphere, dread and a real twist. No gore, no sexual content, no suicide or self-harm, no children harmed, no real people, brands or existing characters, nothing retold from a known story or film.
- One sentence or short group per line. Write numbers and years as words in French. Natural, correct French with all accents; faithful natural English.
- Vary the genre: sea, mountains, trains, theatre, museum, forest, apartment, radio, lighthouse, letters, Africa as well as France.

## Scenes
- Each function returns two cairo surfaces from `surf()`: the picture, and a light layer of `glow()` on black. Coordinates 1920x1080 with a margin of 96/54. Helpers in `engine/lib.py`: rect, poly, lin, glow, text, pine, phone.
- Keep the bottom 250 px free of anything important: captions sit there.
- Call `c.new_path()` before `c.arc` if a point is already open.
