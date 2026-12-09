"""Drop the freshly drawn contribution graph into the glass activity frame.

Usage: python frame_activity.py <frame.svg> <graph.svg> <out.svg>
The frame holds a marker <!--GRAPH x y w h--> giving the box to fill.
"""
import re, sys

frame_path, graph_path, out_path = sys.argv[1:4]
frame = open(frame_path, encoding="utf-8").read()
graph = open(graph_path, encoding="utf-8").read()

m = re.search(r"<!--GRAPH (\d+) (\d+) (\d+) (\d+)-->", frame)
x, y, w, h = m.groups()

graph = re.sub(r"^\s*<\?xml[^>]*\?>", "", graph)
root = re.search(r"<svg\b[^>]*>", graph)
tag = root.group(0)
if "viewBox" not in tag:  # fall back to the graph's own size as its viewBox
    gw = re.search(r'\bwidth="([\d.]+)', tag).group(1)
    gh = re.search(r'\bheight="([\d.]+)', tag).group(1)
    tag = tag.replace("<svg", f'<svg viewBox="0 0 {gw} {gh}"', 1)
tag = re.sub(r'\s(width|height|x|y)="[^"]*"', "", tag)
tag = tag.replace("<svg", f'<svg x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"', 1)
graph = graph[:root.start()] + tag + graph[root.end():]

open(out_path, "w", encoding="utf-8").write(frame.replace(m.group(0), graph))
print("framed graph into", out_path)
