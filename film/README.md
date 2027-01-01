# House film

Builds the 47 s film from the same model data as `index.html`: plan, white walls, upper level and roof, colour, night, snow, front door, dining, living, kitchen.

```
python -m venv venv && venv/bin/pip install bpy numpy scipy pillow pymupdf
node export.js exp                                   # model, textures, terrain out of ../index.html (needs playwright)
venv/bin/python paper.py plan.pdf fonts exp/paper.jpg exp/model.json
for s in oak pacific storm stucco decor; do venv/bin/python $s.py exp; done   # floor, counter and island stone, stair wall plaster, rug
./render.sh venv/bin/python exp frames               # Cycles on CPU, resumable
venv/bin/python post.py frames house-film.mp4 1135
```

`plan.pdf` (layered main level sheet) and the fonts (Caveat, Instrument Sans as `f1..f3.ttf`, `ArchitectsDaughter-Regular.ttf`) are not in the repo.
The pace is set by one table in `timing.py`. Camera keys and light levels are in `scene.py`; furniture and Christmas dressing in `props.py`.
Wood and steel framing is in `frame.py`. For a close-up check of one frame set `CAM=ex,es,ez,gx,gs,gz,lens` (feet, heights above the main floor).
