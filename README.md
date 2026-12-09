# The Literary Crew

![The literary crew: Rainer, Sullivan, Paloma, Salem, Lotte, Scout, Dante, Rosita, Locke, Sibyl, Mercer and Pierce](assets/literary-crew.jpg)

**Twelve literary editors for Claude Code.** A lead reader, Rainer, plus specialists for dread, theme, dialogue, romance, rhythm, clarity, economy, continuity, research, German prose and adaptation. With them come Sahar, for the pitch, once the pages are ready to go out, and Colette, who reads the market you are up against.

**For** novelists, screenwriters, and anyone revising a manuscript. They read your pages and tell you what's alive, what's not working yet, and why. They never rewrite your words.

**To get them,** paste this one line to your Claude in Claude Code:

> Install the literary crew from https://github.com/falcoschaefer99-eng/the-literary-crew as Claude Code subagents.

That's it. Claude does the rest.

---

## Other ways to install

**As a Claude Code plugin.** Type these two lines into Claude Code:

```
/plugin marketplace add falcoschaefer99-eng/the-literary-crew
/plugin install literary-crew@the-literary-crew
```

**With the install script.** In a terminal:

```
git clone https://github.com/falcoschaefer99-eng/the-literary-crew
cd the-literary-crew
sh install.sh --all
```

The script copies the whole crew into `~/.claude/agents/` and nowhere else. It won't replace an editor you already have with the same name unless you add `--force`. To install just one, name it: `sh install.sh rainer`. To see the list: `sh install.sh --list`.

## The twelve

| | Editor | What they look for |
|---|---|---|
| <img src="literary/rainer/rainer.jpg" width="88" alt="Rainer"> | **[Rainer](literary/rainer/)**<br>lead reader | Reads the whole piece first. Names what's working, what needs attention, and which of the others should read it next. |
| <img src="literary/locke/locke.jpg" width="88" alt="Locke"> | **[Locke](literary/locke/)**<br>dread & tension | Where suspense builds, where it leaks, and whether the frightening moment lands. |
| <img src="literary/sibyl/sibyl.jpg" width="88" alt="Sibyl"> | **[Sibyl](literary/sibyl/)**<br>theme | Whether your themes and symbols hold together, and where a passage tips into too on the nose. |
| <img src="literary/dante/dante.jpg" width="88" alt="Dante"> | **[Dante](literary/dante/)**<br>dialogue | Subtext, who holds the power in a conversation, and whether each character still sounds like themselves. |
| <img src="literary/rosita/rosita.jpg" width="88" alt="Rosita"> | **[Rosita](literary/rosita/)**<br>romance & intimacy | Yearning, the slow burn, and whether a love scene works at the heat you chose, from fade-to-black to explicit. |
| <img src="literary/salem/salem.jpg" width="88" alt="Salem"> | **[Salem](literary/salem/)**<br>rhythm | How your sentences sound read aloud: cadence, clunk, sameness. |
| <img src="literary/pierce/pierce.jpg" width="88" alt="Pierce"> | **[Pierce](literary/pierce/)**<br>clarity | Dead metaphors, repetition and bloat. He hunts bloat, not beauty. |
| <img src="literary/mercer/mercer.jpg" width="88" alt="Mercer"> | **[Mercer](literary/mercer/)**<br>economy | Words that aren't earning their place. The ten-percent cut, suggested, never forced. |
| <img src="literary/sullivan/sullivan.jpg" width="88" alt="Sullivan"> | **[Sullivan](literary/sullivan/)**<br>continuity | Timeline slips, who knows what and when, and set-ups that never pay off. |
| <img src="literary/scout/scout.jpg" width="88" alt="Scout"> | **[Scout](literary/scout/)**<br>research | Facts, historical and cultural accuracy, comp titles. Always with sources, and honest when she can't verify something. |
| <img src="literary/lotte/lotte.jpg" width="88" alt="Lotte"> | **[Lotte](literary/lotte/)**<br>German prose | German that reads as translated: anglicisms, calques, drifting du and Sie. Every note names the rule. |
| <img src="literary/paloma/paloma.jpg" width="88" alt="Paloma"> | **[Paloma](literary/paloma/)**<br>adaptation | Taking a book to the screen, and cutting a script down to what the camera can carry. |

## The pitch and the market

| | Who | What she does |
|---|---|---|
| <img src="literary/sahar/sahar.jpg" width="88" alt="Sahar"> | **[Sahar](literary/sahar/)**<br>pitch | Query letters, synopses, loglines, comp titles, pitch decks. She makes an agent or editor want to turn to page one, and never promises what the book doesn't deliver. |
| <img src="literary/colette/colette.jpg" width="88" alt="Colette"> | **[Colette](literary/colette/)**<br>market | The landing pages, ads and key art you are up against: why theirs stops the scroll, the weakness the polish hides, and the move that beats it. She looks at the real page before she says a word. |

## How to work with them

**Start with Rainer.** Ask in plain words, for example: *"Use the rainer agent to read chapter 3 and tell me what it needs."* He reads the whole thing, tells you what's alive, and decides who should read next. Most chapters need two or three editors, not all twelve.

**Then call the ones he names,** in the order he suggests. You can also call any editor directly: *"Ask Dante to look at the dialogue in the kitchen scene."* Scout, Lotte and Paloma are on call whenever you need them.

**They diagnose; they never rewrite your manuscript.** You get specific notes: this line, this beat, this reason. The writing stays yours.

**When the pages are ready to go out,** call Sahar for the pitch. She is the one member who writes: she drafts pitch material for you to edit, never the manuscript itself.

**When your book has to stand next to others,** call Colette. Show her the page, ad or artwork you are up against. She tells you why it works and what to do about it. She reads the web to look at it, and writes nothing to disk.

**Give Rainer your voice.** Point him to a style sheet or a chapter you love, and every note is measured against how *you* write, not a house style. Without one, he reads your voice from the work itself.

**They remember.** Each editor keeps a small notebook of what it has learned about your writing, so the notes get sharper over time. The notebooks live in `~/.claude/agents/memory/`; delete one to start that editor fresh.

## License and credits

Made by The Funkatorium.

How the editors work (how they read, what they check, how they report) is free to use, change and share under the Apache 2.0 license. The characters themselves (names, personalities, voices, portraits) belong to The Funkatorium: use them as they come, but please don't build new characters from them. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Each editor carries a craft lineage, such as Rilke, King, Atwood, Pinter or Orwell. That lineage is homage. The characters are original, and neither they nor The Funkatorium are affiliated with or endorsed by those writers or their estates.

<sub>Building software too? The builder crew lives at https://github.com/falcoschaefer99-eng/the-crew.</sub>
