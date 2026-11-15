# Submission documents

Written 15 Nov 2026. Local copies of the three documents created as Claude artifacts.

| File | What it is | Online copy |
|---|---|---|
| `01_discovery_note.md` | Discovery note, editable source | [Discovery note](https://claude.ai/artifact/JyFYw3hPvcgGZZiaDRyKcZ) |
| `01_discovery_note.pdf` | The same, exported from the online copy (A4, 5 pages) | |
| `02_architecture_note.md` | Architecture note, editable source; the graph is in text form | [Architecture note](https://claude.ai/artifact/JxZuq7p4UHdpZAs6u9BLi5) |
| `02_architecture_note.pdf` | The same, exported with the drawn graph (A4, 6 pages) | |
| `deck/slides/*.html` | The 12 slides, one file each, with speaker notes in `<aside>` | [Steering group deck](https://claude.ai/artifact/2dqvZ28YFYfFAWq3B1PKZG) |
| `deck/deck.json`, `deck/deck.css` | Slide order and shared styles | |
| `deck/preview.html` | All 12 slides on one page for a quick local look | |

## To do before submitting

- **Both notes are over the two-page limit** (5 and 6 pages as exported). They need cutting.
- The architecture note and the demo slide describe the React interface, demo sign-in and tracing as designed (tracing tool changed from Langfuse to LangSmith on 15 Nov, D157, D182). They are not built yet; reconcile after the code changes.
- The cover has `[Your name]` and the demo slide has `[LIVE URL]`.
- The deck's slide layouts were sized by estimate and have not been viewed rendered. Page through the online copy for overflow.
- `deck/preview.html` is an approximation: arrows and table rules are drawn by the page's own styles, not by the slide viewer. Present and export from the online copy.
- The `.md` files were written from the same text as the online copies. If you edit one, the other does not follow.
- No figure here has been through the verifier, and nothing was added to `notes/`.
