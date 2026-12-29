# Audit: their letters and ours

How two games fill the screen with ASCII, compared with Ascicle. Only what beats ours is taken.

Looked at: 8 of 8 Steam screenshots of ASCII Realms and 9 of 10 of Unlit Night, up close and measured. Each trick was then tried alone on our coffee cup, solar system and city, and together on the mountains.

Not checked: how the games move, and how their code works. Neither developer explains it publicly.

| What | Theirs | Ours | Verdict |
|---|---|---|---|
| Painted backgrounds | 58 to 89% of the screen is nearly black | 15% with the brighter backgrounds | Theirs. Remove ours |
| Shadows | Same letters in darker colours | Thinner letters in bright colours | Theirs. It helped every scene |
| Rough things: rock, snow, grass | Letters that look like the material | The same ten letters for everything | Theirs |
| Smooth, round things: cup, moon, planets | Mostly flat, two or three tones | A smooth step from `.` to `@` | Ours. Mixed letters made them noisy |
| Edges of big, flat shapes | Drawn with `/ \ ( ) _` | None | Theirs |
| Edges of small or round shapes | Drawn too | Soft edges | Ours. Outlines put bars across the cup and broke the planets |
| Glow | Soft haze, not letters | Letters, and light falls on what is behind | Ours, with a faint haze at most |
| Quiet surroundings | Sparse, dim ground | Often as strong as the subject | Theirs, done in each scene |
| Size of letters | About 400 across | 156 in the user's window | Theirs, through the terminal's font size |
| Tilted, overlapping, mixed sizes | Unlit Night only | Not possible in a terminal | Leave it |
| Clear at first glance | Often dark and busy | One clear subject | Ours |
| Runs in | Its own window, with a graphics card | Any modern terminal, a few lines of Python | Ours |

## What we learned

**The rule:** letters make the picture. Painting behind them is only a rare helper.

**How the games look full**
- Letters look like the material: grass `| \ /`, dirt `. , ;`, bodies `# @ %`.
- Colour shows the light. Shadows keep their letters, only darker.
- Edges use `/ \ ( ) _`, often a little brighter.
- Neighbouring letters differ slightly, so nothing looks flat. Only on rough things.
- Dim, sparse surroundings around a dense, bright subject.
- Very small letters. One nearly black background, with a faint haze only around glowing things.

**Letters that worked in our mountain test, from dark to bright**
- Snow: `%8&` `#8%` `W#M` `@MW` `@M#` `@@M`
- Rock: `;:,` `/;:` `\/x` `x%/` `%#\` `#%&`
- Cloud: `.:o` `o:c` `oec` `o0e` `O08` `08O`
- Pine: `|!^` `^|/` `^A|`
- Water: ` -~` `~-~` `~=~` `=~=`, without outlines
- Smooth things, such as the moon: today's `.:-=+*#%@`

**More rows, smaller letters**
- More characters do look more alive: more steps between dark and bright. 86 to 100 rows is best (font 7 or 6).
- Above that, letters blur into grey texture and it stops looking like ASCII.
- Rows only smooth the edges. Detail must still be drawn, and typed things such as birds and fish shrink.

**Drawing a subject by hand, learned from the cruiser**
- Heavy letters `@ # 8 %` for the body, round ones `d b P Y ( ) . '` for the edges. Thin `/ | _` alone look like a stick figure.
- Light on top, dark below, in three tones for each part.
- 38 by 11 letters looks real, 18 by 5 only simple. The same bike built from shaded shapes looked blurry.
- It stays small on screen because the font is small, not because it has few letters.
