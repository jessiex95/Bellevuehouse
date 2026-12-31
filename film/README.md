# House film

Builds the 23 s film from the same model data as `index.html`: plan, white walls, colour, night, snow, upper level, front door, dining, living, kitchen.

```
python -m venv venv && venv/bin/pip install bpy numpy scipy pillow pymupdf
node export.js exp                                   # model, textures, terrain out of ../index.html (needs playwright)
venv/bin/python paper.py plan.pdf fonts exp/paper.jpg exp/model.json
./render.sh venv/bin/python exp frames               # Cycles on CPU, resumable
venv/bin/python post.py frames house-film.mp4 552
```

`plan.pdf` (layered main level sheet) and the fonts (Caveat, Instrument Sans as `f1..f3.ttf`) are not in the repo.
Timeline, camera keys and light levels are in `scene.py`; furniture and Christmas dressing in `props.py`.
