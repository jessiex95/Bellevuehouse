# House film

Builds the 51 s film from the same model data as `index.html`: plan, main level framing, its furniture set down in white, upper framing and furniture, roof and deck framing, colour, roof deck lounge, night, snow, front door, dining, living, kitchen, plan.

```
python -m venv venv && venv/bin/pip install bpy numpy scipy pillow pymupdf
node export.js exp                                   # model, textures, terrain out of ../index.html (needs playwright)
venv/bin/python paper.py plan.pdf fonts exp/paper.jpg exp/model.json
for s in oak pacific storm stucco walls decor; do venv/bin/python $s.py exp; done   # floor, counter, entry floor and island stone, stair wall plaster, rug
./render.sh venv/bin/python exp frames               # Cycles on CPU, resumable
venv/bin/python post.py frames house-film.mp4 1236
```

`plan.pdf` (layered main level sheet) and the fonts (Caveat, Instrument Sans as `f1..f3.ttf`, `ArchitectsDaughter-Regular.ttf`) are not in the repo.
The pace is set by one table in `timing.py`. Camera keys and light levels are in `scene.py`; furniture and Christmas dressing in `props.py`.
Wood and steel framing is in `frame.py`, planting in `plants.py`. For a close-up check of one frame set `CAM=ex,es,ez,gx,gs,gz,lens` (feet, heights above the main floor).
