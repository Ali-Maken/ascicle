# Brief for scene builders

You build one moving ASCII scene with the `ascicle` framework, as a beginner would.

Read only these first:
- /Users/muhammadali/dev/sandbox/ascii/ascicle/README.md (the guide)
- The code style: follow it strictly
- /Users/muhammadali/dev/sandbox/ascii/city/, /Users/muhammadali/dev/sandbox/ascii/mountains/ and /Users/muhammadali/dev/sandbox/ascii/ascicle/models/ (finished scenes and shared parts, as examples of style and folder layout)

Do not read or change the framework's source. If the guide leaves you stuck, find another way and note it in your report. The report matters as much as the scene.

## Look
- Cinematic and calm, like the video of a synthwave or lo-fi song. Wide view, real depth: far layers hazy, close layers darker, sliding or moving at different speeds.
- Subjects small and simple, no fussy detail, but clearly recognisable at first glance.
- One main attraction. Sky, clouds and water stay calm around it: few colours, no competing brightness, clear edges between sky, land and water.
- Rich and full: like a photo from afar. Harmonious colours, not random ones. Smooth, subtle movement, nothing frantic.
- The letters make the picture. Nothing is painted behind them. Rough things get their own `letters` with `grain`, big flat things an `outline`, and the main attraction is a `Sprite` drawn by hand in two sizes, with one sprite per colour, like `models/cruiser.py`.
- Tiny things (a bird, a window, a leaf) are a `Sprite` or a small shape, never `Text`, because `Text` shrinks with the font.
- More letters only add detail. Nothing may move or change size between 43 and 100 rows.

## Rules
- Files in the folder you are given: `main.py` tells the story. Every part has its own file with a preview, as in the guide under "Build from parts". Every file short and easy to read, under 100 lines. Never cram code to save lines: one idea per line, lines under 120 characters.
- Only `ascicle`, `models` and the standard library. No terminal codes, no comments, no numbers that need explaining.
- Reacts to the mouse. At least 80% of the screen filled. Under 67 ms per frame at 363x100, measured with `mise exec -- python -m tests.measure_speed YOUR/main.py`.
- Must look good at 156x43 (the user's window, judge this first) and at 100 rows (`--columns 284 --rows 100 --letter-width 4.18 --letter-height 7.1`), and still be clear at 100x30.
- If you want a part from another scene, do not copy or move it. Make a simple one of your own and name the wish in your report.

## Check your work by looking
Run from `/Users/muhammadali/dev/sandbox/ascii/ascicle`:

```
mise exec -- python -m tests.take_picture YOUR/main.py DRAFTS/name.png --columns 156 --rows 43 --frames 30 --mouse 0 80
```

It prints the speed and saves a picture that looks like the user's terminal. Everything after the picture's name is optional. Open the picture and judge it hard: would a stranger name the scene in one second? Improve and look again, at least four rounds. Compare 30 with 150 frames to judge movement, and use `--mouse` to check the reaction.

Keep pictures and trial files in the drafts folder you are given, never in the scene's folder. Work only in these two folders. Do not use git, install or delete anything, stop programs you did not start, or start other agents. Your pictures and measurements share the computer with other work, so run at most two at a time.

## Report (short)
1. Path, line count, speed at 363x100, fill at 156x43 (share of characters that are not spaces, from `--frame 30`), path of the best picture, and what you are not happy with.
2. Where the guide or framework made you stuck, guess, or write maths or workarounds yourself, most painful first, with the few lines you had to write and what you wished you could have written.
