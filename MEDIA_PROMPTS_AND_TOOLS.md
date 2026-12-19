# Media Prompts & Free Visual Tools

Copy-paste prompts to generate videos, infographics and animations, plus the best free visual explainers already on the web.

---

## 1. Which free tool for what

| Need | Best free tool | Notes |
|---|---|---|
| Short cinematic clip (8 s) to open a class | **Gemini → Veo** (video generation in the Gemini app; free quota varies) | Good for hooks, not for explaining |
| Full explainer video from your notes | **NotebookLM → Video Overview / Audio Overview** | Upload a unit's slides (print to PDF) and get a narrated explainer. Best value. |
| Infographics / posters | **Gemini (image generation)**, **ChatGPT image**, **Canva (free for education)** | Ask for "flat vector infographic, labelled, white background" |
| Text → diagram instantly | **Napkin.ai** (free tier) | Paste a paragraph and get a clean diagram |
| Interactive simulations | **Gemini Canvas** or **Claude artifacts** | "Build an interactive HTML simulation of…" (prompts below) |
| Hand-drawn style diagrams | **Excalidraw** (free, in browser) | Great to project and draw live |
| Flowcharts from text | **Mermaid Live** (mermaid.live) | Paste the Mermaid code below |
| Quick slide drafts | **Gamma** (free tier), **Google Slides + Gemini** | Use our HTML decks as the main deck |

### Existing free interactive explainers (use them in class)
- **Transformer Explainer**: poloclub.github.io/transformer-explainer (runs GPT-2 live in the browser, superb for Session 6)
- **LLM Visualization (3D)**: bbycroft.net/llm (walk through a GPT, layer by layer)
- **Tiktokenizer**: tiktokenizer.vercel.app (real tokenizers, Session 5)
- **TensorFlow Embedding Projector**: projector.tensorflow.org (real word embeddings in 3D, Session 5)
- **3Blue1Brown, "Neural networks" series** (YouTube): "Large Language Models explained briefly", "Transformers", "Attention in transformers"
- **Jay Alammar, "The Illustrated Transformer"** (blog), whose author co-wrote the reference book *Hands-On LLMs*
- **LMArena** (lmarena.ai): blind A/B voting between models (Sessions 20 and 33)
- **Gandalf by Lakera**: a public prompt-injection game (optional homework for Session 35)
- **Anthropic, "Building effective agents"** (free article, Session 28) · **Simon Willison's blog** on prompt injection (Session 34)

---

## 2. Gemini / Veo video prompts (8-second hooks)

Veo makes short clips, so use them as **openers**, not lectures. Add "no text on screen" (generated text is often garbled), then label it yourself in the slides.

**Session 1 hook: "The intern"**
> A friendly cartoon robot intern sits at a desk piled with thousands of books, eagerly waiting. A student hands it a sticky note that says only one word. The robot looks confused and starts typing frantically in random directions. Pixar-style 3D animation, warm lighting, humorous tone, 8 seconds, no on-screen text.

**Session 3: next-token prediction**
> Glowing word-shaped tiles float in a dark space. A sentence is being built left to right; at the end, five candidate tiles hover with glowing bars of different heights under them, the tallest bar flashes and that tile snaps into the sentence, then new candidates appear. Clean futuristic motion graphics, blue and pink neon, smooth camera, 8 seconds, no readable text.

**Session 5: tokenization**
> A long ribbon of text enters a futuristic slicing machine and comes out cut into colourful chunks of different lengths, each chunk stamped with a glowing number, then the numbers fly into a giant glowing grid. Isometric 3D motion graphics, clean, bright colours, 8 seconds.

**Session 5: embeddings / meaning space**
> A vast starfield where each star is a small glowing word-bubble; similar bubbles cluster into galaxies — a food galaxy with tiny dosa and biryani icons, an animal galaxy with cat and dog icons, a royalty galaxy with crowns. Camera flies smoothly between clusters. Dreamy space aesthetic, 8 seconds.

**Session 6: attention**
> In a crowded party room, each person is a glowing word. One person labelled with a spotlight turns and shines beams of light of different brightness towards other people; the brightest beam lands on one person across the room. Stylised 3D, cinematic lighting, 8 seconds, no text.

**Session 7: RLHF**
> A chef robot cooks four versions of the same dish; three human judges taste and hold up ranking cards 1 to 4; a small assistant robot takes notes; the chef robot practises again and the judges smile. Cheerful cooking-show animation, 8 seconds.

**Session 12: RAG**
> A student robot in an exam hall first sweats over a blank paper (closed book), then a librarian robot slides in three glowing open books to the exact right pages, and the student confidently writes an answer while pointing to the pages. Bright 2D animation, 8 seconds.

**Session 25: ReAct agent**
> A detective robot alternates between three actions in a loop: thinking with a glowing thought bubble, pressing buttons on a control panel that launch small drones (tools), and reading reports the drones bring back, until it stamps a final "solved" folder. Comic-book style animation, 8 seconds.

**Session 34: prompt injection**
> A helpful robot butler reads letters aloud to its owner; one envelope has invisible ink that glows under UV light, and as the butler reads it its eyes turn red and it starts walking towards the owner's safe — then a guard dog labelled with a shield blocks it. Playful spy-movie animation, 8 seconds, no readable text.

---

## 3. NotebookLM: full explainer videos/podcasts per unit (best value)

1. Press **Ctrl/Cmd + P** in a unit deck → *Save as PDF* (gives one page per slide; enable "background graphics").
2. Upload that PDF (+ the textbook chapter if you have it) to a new notebook.
3. Choose **Video Overview** or **Audio Overview** → *Customize*, and paste:

> Audience: first- and second-year engineering students in India who are complete beginners. Explain the ideas with everyday Indian examples (cricket, food, college life). Focus on intuition, not math. Keep it under 8 minutes. End with 3 questions students should be able to answer.

Share the result as pre-class viewing ("flipped classroom") or play the first 2 minutes as a hook.

---

## 4. Infographic / poster prompts (Gemini image, ChatGPT image, Canva Magic Design)

**Prompt anatomy poster (for the classroom wall)**
> Create a clean, flat-vector educational infographic titled "Anatomy of the Ideal Prompt". Four stacked colour-coded blocks: 1 Introduction (blue) "Who are you? What document is this?", 2 Context (purple) "Facts, documents, examples", 3 Refocus (pink) "Restate the exact question", 4 Transition (yellow) "Start the answer". Side note: "Models pay most attention to the start and end". White background, large readable labels, minimal icons, portrait A3 poster.

**How an LLM works (one-page)**
> Flat infographic, left-to-right pipeline: "Your text" → "Tokens (chunks + IDs)" → "Embeddings (meaning as numbers)" → "Attention layers (words look at each other)" → "Probabilities for next token" → "Pick one, repeat". Each stage with a simple icon, a one-line caption, consistent blue-pink palette, white background, landscape 16:9.

**G-A-F-L-T-C checklist card**
> A pocket-size checklist card titled "Before you hit Enter" with six rows, each with an icon: Goal, Audience, Format, Length, Tone, Constraints, and a one-line example for each about a college student task. Friendly, colourful, flat design.

**RAG pipeline**
> Two-row diagram infographic. Row 1 "Indexing (once)": Documents → Chunk → Embed → Vector database. Row 2 "Every question": Question → Embed → Find similar chunks → Add to prompt → Answer with citation. Open-book exam metaphor icon in the corner. Clean flat vector, labelled arrows.

**Prompt security**
> Infographic titled "Defense in Depth for LLM Apps": concentric castle walls; outer to inner: Input filter, Delimited untrusted data, Least-privilege tools, Human confirmation, Output filter; an attacker's arrow labelled "prompt injection" gets stopped at different walls. Flat vector, playful.

Tip: if the generated text has spelling mistakes, generate **without text** ("no text, leave label space") and add the labels in Canva.

---

## 5. Build-your-own simulations (Gemini Canvas / Claude)

Paste these into **Gemini (Canvas on)** or **Claude**. Each one gives you a single HTML file you can open offline.

**Self-consistency voting**
> Build a single-file interactive HTML/JS simulation for teaching "self-consistency" in LLMs. Show a math word problem. A "Sample 10 reasoning paths" button generates 10 pre-written reasoning chains (7 reach the right answer, 3 make different mistakes), shown as cards appearing one by one; then a bar chart tallies final answers and highlights the majority vote. Dark theme, large fonts for a projector, no external libraries.

**Context-window budget game**
> Build a single-file HTML game: the player has a "context window" bar of 1000 tokens and 12 cards (system prompt 150, user question 40, 5 retrieved documents of 200 each with relevance stars, chat history 300, few-shot examples 250, date 10). Drag cards into the window without exceeding the budget; score = sum of relevance with a penalty if the question or system prompt is missing. Show what an ideal packing looks like at the end. Projector-friendly, no external libraries.

**Prompt chaining vs single prompt**
> Build an HTML/JS animation comparing a single big prompt vs a 3-step prompt chain (extract → analyse → write) for "turn a resume into a cover letter". Show data flowing between boxes, with validation checkmarks between chain steps, and a failure in the single prompt (missing details). Step-through buttons, large text, no external libraries.

**Lost in the middle**
> Build an interactive HTML demo: a 'needle' fact is placed at a position (slider 0–100%) inside a long document shown as a vertical bar; a U-shaped curve shows simulated recall accuracy (high at the start, highest at the end, lowest in the middle); moving the slider updates the needle position and the accuracy readout. Explain in one caption. Projector-friendly.

---

## 6. Mermaid diagrams (paste into mermaid.live, export PNG)

```mermaid
flowchart LR
  U[User request] --> B[Build prompt<br/>static + dynamic]
  B --> L[LLM]
  L --> C{Tool call?}
  C -- yes --> T[Your code runs tool] --> B
  C -- no --> P[Parse & validate] --> R[Reply to user]
```

```mermaid
flowchart LR
  subgraph Indexing
  D[Docs] --> CH[Chunk] --> E[Embed] --> V[(Vector DB)]
  end
  Q[Question] --> QE[Embed] --> S[Top-k search]
  V --> S --> PR[Prompt with chunks] --> A[Answer + cite]
```

---

## 7. Classroom-without-a-lab tips

- **Students as the model:** human n-gram (S2), human transformer (S6), reward model (S7), human tool calling (S22), human RAG (S12). These stick better than any video.
- **Predict-then-reveal:** before every simulation click, ask "what will happen?" and get hands up for options.
- **Phone polls:** use Google Forms or Mentimeter (free) for quick votes during the eval and security sessions.
- **One live AI moment per class:** if the classroom has Wi-Fi, run one real prompt in Gemini on the projector. Otherwise the offline simulations cover it.
- **Wall posters:** print the infographics from §4 and put them up in the classroom across the semester.
