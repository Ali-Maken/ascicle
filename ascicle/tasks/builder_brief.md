# Brief for scene builders

You build one moving ASCII scene with the `ascicle` framework, as a beginner would.

Read only these first:
- /Users/muhammadali/dev/sandbox/ascii/ascicle/README.md (the guide)
- The code style: follow it strictly
- /Users/muhammadali/dev/sandbox/ascii/city/ and /Users/muhammadali/dev/sandbox/ascii/aquarium/ (finished scenes, as examples of style and folder layout)

Do not read or change the framework's source. If the guide leaves you stuck, find another way and note it in your report. The report matters as much as the scene.

## Look
- Cinematic and calm, like the video of a synthwave or lo-fi song. Wide view, real depth: far layers hazy, close layers darker, sliding or moving at different speeds.
- Subjects small and simple, no fussy detail, but clearly recognisable at first glance.
- One main attraction. Sky, clouds and water stay calm around it: few colours, no competing brightness, clear edges between sky, land and water.
- Rich and full: like a photo from afar. Harmonious colours, not random ones. Smooth, subtle movement, nothing frantic.
- Tiny things (a small fish, a bird, a window) read best as `Text`. Big things read best as shapes.

## Rules
- Files in the folder you are given: `main.py` tells the story. Every part has its own file with a preview, as in the guide under "Build from parts". Every file short and easy to read, under 100 lines. Never cram code to save lines: one idea per line, lines under 120 characters.
- Only `ascicle`, `models` and the standard library. No terminal codes, no comments, no numbers that need explaining.
- Reacts to the mouse. At least 80% of the screen filled. Under 67 ms per frame at 156x43 (the Mac is in low power mode, so this is the slow case).
- Must look good at 156x43 (the user's window, judge this first), and also at 100x30 and 200x60.

## Check your work by looking
Run from `/Users/muhammadali/dev/sandbox/ascii/ascicle`:

```
mise exec -- python -m tests.take_picture YOUR/main.py YOUR/drafts/name.png --columns 156 --rows 43 --frames 30 --mouse 0 80
```

It prints the speed and saves a picture that looks like the user's terminal. Everything after the picture's name is optional. Open the picture and judge it hard: would a stranger name the scene in one second? Improve and look again, at least four rounds. Compare 30 with 150 frames to judge movement, and use `--mouse` to check the reaction.

Work only in your own folder. Do not use git, install anything or start other agents.

## Report (short)
1. Path, line count, speed and fill at 156x43 and 200x60, path of the best picture, and what you are not happy with.
2. Where the guide or framework made you stuck, guess, or write maths or workarounds yourself, most painful first, with the few lines you had to write and what you wished you could have written.
