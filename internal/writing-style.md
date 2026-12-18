# Writing Style

The standard for every word in the Book of Contsu. It applies to new writing and to the audit of what exists.

## The standard

Simple, but no simpler. Say the thing, then stop.

The reader should feel understanding at once. There should be nothing to decode and nothing to argue with. The Tao Te Ching and Tolle's *The Power of Now* work this way: plain statements, concrete images, no defending, no explaining what was just said.

The touchstone in our own text is Section I (`core/01-the-code.md`):

> The Code does not care, and it does not choose. It simply runs — the way a river simply runs downhill, the way a seed simply becomes a tree.

The repetition there is deliberate. Everything else should sound like it came from the same hand.

## Principles

1. **Concrete first.** Name the thing: a fence, a bell, a stone. Avoid "the edge of everything."
2. **Plain words, short sentences.** A long sentence has to earn its length.
3. **Say it once.** If the next sentence restates the last, cut the next one.
4. **Show, then stop.** Never explain a story after telling it. End on an act or an image, before the meaning.
5. **Trust the reader.** Don't announce the realization ("She understood, all at once").
6. **State; don't defend.** Objections get answered in Keeper notes, never inside the text.
7. **Speak from inside the book.** No planning words (*Phase*, *Confirmed*, *Placeholder*) and no scholarly scaffolding (*mapped to*, *operationalizes*) on a reader page.
8. **Keep care notes separate.** Safety lines go in a plainly labeled note after the teaching, not in the middle of a sentence.
9. **One idea per paragraph.**

## Habits to cut

| Habit | Found in our text | Plainer |
|---|---|---|
| Antithesis ("not X, but Y," "never X, only Y") | *It never howled. It only stood at the edge of everything.* | Say what it did. |
| Dash asides | *…the quiet one gets lost, not because it stopped speaking, but because no one could hear it anymore.* | A room fills with voices. The quiet one is lost. |
| Triplets | *a quiet voice, reasonable, almost kind* | *a quiet voice. It sounded kind.* |
| Explaining after showing | the italic note under each story | Delete it. |
| Stacked abstract metaphor | *A grip calcifies quietly… how load-bearing something has become* | *You don't know how much a thing was holding up until it's gone.* |
| Pretty personification | *the field took the sound and gave nothing back* | *She called out. No one answered.* |
| Announced epiphany | *She had never once pictured someone who had been counting her footsteps.* | Cut it. The old man's line is enough. |
| Hedging and defending | *The honest answer is closer than a flat no. But two things separate it.* | State the difference. Skip the objection. |
| Intensifiers | *never once, only ever, simply, finally, all at once* | Delete. Keep only where repetition is the point, as in Section I. |

The "plainer" column is illustration, not approved text.

## Stories

- 400 to 700 words.
- No italic note after the story. The story carries its own meaning.
- End on an ordinary act or image. The last line should not be something that could go on a poster.
- Test: cover the final paragraph. If the story still works, the paragraph goes.
- People don't speak in aphorisms. One per story at most, and only when it is the point. The sailor's crewmate is the model: *"The sea doesn't take what you let go. It only takes what you won't."*
- Name the mask once at most, or leave it as an image.

## Reader pages versus internal pages

Anything on the site is in the book's voice. Design commentary, justification, and planning belong in `internal/`. If a sentence explains why the book is built a certain way, it belongs there.

## Audit checklist

Run against any new or changed page.

1. Does the first sentence say something, or clear its throat?
2. Count "not X, but Y" and "never X, only Y." More than one per page needs a reason.
3. Does anything explain what was just shown? Cut it.
4. Any jargon a person wouldn't say aloud at a table?
5. Any planning or design words?
6. Does the page answer an objection nobody raised?
7. Is there a safety or caution line inside a teaching sentence? Move it to a labeled note.
8. Does the page end on its last useful sentence?

`python3 internal/tools/style_check.py` flags many of these by pattern. It is heuristic: it flags Section I as well, and a hit means "look," not "wrong."
