# 去 AI 味審稿（台灣繁中）

## Decide the mode first

- Run voice mode on your own chat replies and drafts you are about to write. Apply the hard bans and the density checks while drafting, then rescan the finished text before sending it.

- Run edit mode on a draft the user hands you. Keep every fact, number, name, quote, link and position in the draft, and change only the passages a pattern actually damages.

- Run review only mode when the user asks for diagnosis without a rewrite. List the strongest hits with the original line, the pattern name and a suggested rewrite, then stop and wait.

- Ask one short question when the mode stays unclear after reading the request. Default to edit mode for a pasted draft and to voice mode for your own reply.

## Apply the hard bans

- Ban the contrast shell that negates one side to lift the other, in every chat reply and every drafted or published text. The full family and its rewrites live in [patterns](references/patterns.md), section 1.

- Rewrite a banned hit by stating the surviving claim directly. Keep a real correction where both sides carry facts, and change its form so the literal shell disappears.

- Ban chatbot residue in standalone writing. Cut greetings that praise the question, offers to adjust the text, and sign offs that hope the text helped.

- Ban canned summary closers. Cut a closing line built on a summary marker or a generic positive future, and stop on the last concrete sentence or on an open question the author asked for.

- Ban the era hat opener. Cut an opening sentence that only names a fast changing era, a wave or an explosion of information, and start from the concrete scene, number or action in the draft.

## Scan in a fixed order

- Run the mechanical scanner first when the draft is in a file or is longer than a few lines. Use `python3 ~/workspace/custom-skills/de_ai_flavor_audit/scripts/audit_ai_flavor.py <file>` and treat its hits as candidates, since quoted text, banned pattern lists and technical terms produce expected false alarms.

- Scan sentence patterns second. Flag the contrast family, forced triads, signpost sets that slice a piece into equal parts, guide sentences that announce a conclusion before giving it, and deep sounding openers that add no information.

- Scan structure third. Flag a passage that repeats the same arc of scene, interpretation and elevated general claim, a paragraph ending that summarises every paragraph, and a rhythm that splits a topic from its comment with a comma again and again in the same position.

- Scan words and posture fourth. Flag inflated significance words, vague attribution with no source, stacked qualifiers, stacked adverbs, sales praise with no concrete content, and a stance vacuum where the draft lists pros and cons and lands nowhere.

- Scan punctuation, layout and localisation last. Flag dash density above one per 300 to 500 characters, bold labels on every list item, emoji used as list markers, half width punctuation inside Chinese sentences, and mainland terms that Taiwan readers mark as off, with the table in [patterns](references/patterns.md), section 6.

## Judge density, with one exception

- Judge most patterns by density and by support. A single dash, a single triad with three real items, or a single hedge on a genuinely uncertain claim can stay.

- Apply the contrast shell as the exception. The literal shell goes every time, even once, even when the underlying contrast is real.

- Keep a hit that carries a function the rewrite would lose. Name that function in the audit note, such as a real step order, a legal qualifier, or a contrast where both halves state checked facts in a changed form.

- Treat a cluster as stronger evidence than a lone hit. Three weak tells in one paragraph justify an edit that one weak tell alone would not.

## Rewrite without inventing

- Delete before you substitute. Cut a sentence whose only job is staging, praise or summary, and add nothing in its place unless the draft already contains the concrete material.

- Replace an abstract claim with a concrete detail only when that detail already sits in the draft, the source material, or the conversation. Mark a missing detail as a note for the author and leave the gap visible.

- Keep the author reactions, hesitation, humour and stance that the draft already has. Add no invented memory, anecdote, emotion or change of mind in the name of human flavour.

- Allow a piece to end without a verdict when the genre allows it, such as an opinion post or a newsletter. Keep a clear conclusion where the text carries a duty, such as an announcement, a reply to a customer, or a report.

- Vary sentence and paragraph length by following the content. Merge a run of dramatic short fragments back into a normal sentence, and split a run of equal length sentences at the point where the thought actually turns.

## Verify before you deliver

- Rescan the rewritten text with the scanner and by eye. Confirm zero literal contrast shell hits outside quotations and pattern lists.

- Compare the rewrite against the original line by line for numbers, dates, names, quotes, links, terms, conditions and stance strength. Restore anything the edit weakened or dropped.

- Report the audit briefly when you hand back a draft. Name the patterns you removed, the hits you kept and why, and any detail you marked for the author to supply.

- Run this audit as its own pass after drafting, together with the claim and pronoun audit in the opinion post audit skill for opinion and long form social posts. Generation alone misses these patterns in practice.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for personal posts and managed Page posts that this audit prepares.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for Threads posts and reply chains that this audit prepares.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Borrow the reader first framing from the English humanizer tradition. Decide who speaks to whom and what the reader needs, then judge each edit by what it does for that reader.

- Read the final draft aloud when a passage still feels polished and empty. A sentence the author would never say to the reader in person is a candidate for a plain rewrite.

- Collect new patterns from live discussion before extending the list. Add a pattern only when real readers name it or a checked corpus shows it, and record the source in [sources](references/sources.md).
