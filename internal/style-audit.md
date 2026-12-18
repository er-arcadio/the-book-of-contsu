# Style Audit — first pass

Measured against `writing-style.md`. This is findings only: no page has been edited. Each finding is tagged with the action it needs:

- **Rewrite** — wrong voice; needs new words.
- **Cut** — the line explains what's already shown.
- **Move** — the content is fine but belongs in `internal/` or a labeled care note.

## Status

**Applied (second pass):** 12 moves, 7 cuts, and the story 1 rewrites.
- Moved out of reader pages into `design-notes.md`: the memory-aid and morals-vs-practices notes, the tattoo and vivid-acts rationales, the community-layer justification, the planning header on the rites, the scholarly intro on children, the placeholder, the Hero's Journey editing note, and the masks-table aside.
- The safety line in Release is now a separate "Care note."
- Cut: the "two mediums" sentence, the community closing paragraph, the italic notes under stories 1, 2 and 3, and the "relief" sentence in story 2.
- Story 1: the Wolf line, the personification, the flourish, the epiphany, and the ending (now option B).

**Left alone on purpose:** the home slogan and The Sailor's Anchor (both approved by you); the 2 story 9 cuts wait on your say-so.

**Pending, for review page by page:** the remaining rewrites, including all of Not God, the Static, the Question, the Return, the Release teaching, the six-practices table, the stories 2 and 3 antitheses, and the rites and community wording.

## Overall

The strongest text is the framing story (Sections I, III, IV, VI) and the rites. The weakest is anything written as design documentation that ended up on a reader page: the practices table, Not God, the community layer, and several notes and headers. The stories repeat one habit, an italic note that explains the story.

Dash density per 100 words is highest in `children/transmission` (6.7), the home page (5.5), and `core/concepts` (4.1). Most other pages are under 3. The checker (`python3 internal/tools/style_check.py`) lists the rest.

## Home and core

**index.md**
- **Rewrite** · antithesis slogan
  > an indifferent universe, but never an unwitnessed one

  Approved wording, but it is the "not X, but Y" shape in the first sentence a visitor reads.

**core/concepts.md**
- **Cut** · explains the image
  > the same phenomenon in two mediums

  Thread and Ripple are already clear from the two images. This sentence reads like a design note.

**core/01-the-code.md** — the reference voice. One light flag:
- **Rewrite** · intensifier
  > has never once looked away

  Mildly sentimental. "has never looked away" is cleaner.

**core/02-the-static.md**
- **Rewrite** · antithesis
  > It is not a punishment, and it was not earned.
- **Rewrite** · antithesis with dash
  > the quiet one gets lost, not because it stopped speaking, but because no one could hear it anymore
- **Rewrite** · abstract, over-explained
  > They are the Hero's own noise, given a shape, so it can finally be seen and met instead of only felt.
- **Move** · designer commentary in the masks table
  > the one mask that wins

**core/03-the-question.md**
- **Rewrite** · repeated "It… It…" cadence
  > It arrives already moving. It does not stand still to be discovered.
- **Rewrite** · fragment antithesis
  > Not because it was answered. Because it was finally being lived instead.

**core/04-the-return.md**
- **Rewrite** · antithesis
  > not because the stories explained the dark, but because they proved that ordinary people had walked through it before
- **Rewrite** · "never… only ever"
  > It only ever belonged to whoever needed it next.

## Stories

**01 The Separate House** — the lines you flagged, plus the ending.
- **Rewrite** · polished aphorism
  > It never howled. It only stood at the edge of everything and made distance sound like wisdom.
- **Cut** · announced epiphany
  > She had never once pictured someone who had been counting her footsteps.
- **Cut** · the story explains itself
  > Nothing in the story asks Mara to trust blindly.
- **Rewrite** · pretty personification
  > the field took the sound and gave nothing back
- **Rewrite** · flourish
  > slower than she would have believed a person could walk and still arrive
- **Rewrite** · the ending (see below)
  > It had a gate in it, and she had never tried it. It had never been locked. The latch lifted from either side.

**02 The Same Road**
- **Rewrite** · antithesis
  > It does not ask in order to find out. It asks to find somewhere to put the blame
- **Cut** · tells the feeling
  > He did not feel punished. He felt something closer to relief
- **Cut** · closing note
  > The Code offered the younger brother the same page and the same lamp it offered the elder.

**03 The Loud Room**
- **Cut** · closing note
  > The room was never the problem.
- **Cut** · explains the moral
  > What changed was that, for one minute, nothing was asked of Idris except that he be exactly where he was.

**09 The Sailor's Anchor** — approved by you, so audit only.
- **Cut** · explains after showing
  > That readiness should have been the first sign. The truth doesn't usually need defending that fast.
- **Cut** · states the moral
  > He understands, all at once, that he hadn't been wrong about the boat — he'd been wrong about the chest.

### Why the ending of The Separate House fails

You're right about it, for three reasons.

1. **It doesn't add up.** Mara left the basket at *his* gate. The new lines introduce a gate in the *fence*, as if the barrier had been openable all along. The story never set that up, so the reveal feels arbitrary.
2. **It tells the metaphor.** "The latch lifted from either side" is a thesis statement. It's the same habit as the italic note, moved inside the story.
3. **The cadence is the tic.** Three short declaratives in a row ("It had… It had never… The latch…") make a drumroll, which is how a slogan lands.

The old man's line, "I've watched for you ever since," is the real ending. Three options, none applied:

- **A. Stop at the walk.** End on "He walked her home in the dark, one slow step and then another, and neither of them hurried." Nothing explained, nothing resolved.
- **B. A plain next morning.** End with Mara carrying a second basket to his gate and knocking. It repeats the opening act, changed by one action, and says nothing about what it means.
- **C. End at her gate.** He tips his hat and goes back across the field, the lantern swinging. A small image and no moral.

## Practices

**practices/six-practices.md**
- **Rewrite** · consulting vocabulary
  > Moral(s) It Operationalizes
- **Rewrite** · analytical register
  > Reactive living — run by whatever's loudest (ads, outrage, impulse) instead of your own Code
- **Move** · design note in the reader page
  > the one deliberate redundancy
- **Move** · "memory aid" explaining the book's imagery
  > the word running through the rest of the book's imagery
- **Rewrite** · cost-benefit hedge
  > the cost of being wrong is low
- **Rewrite** · engineering metaphor
  > A grip calcifies quietly.
- **Move** · safety line inside a sentence; make it a labeled care note
  > This is about testing over-reliance, not a substitute for real safety support if a relationship involves harm
- **Rewrite** · antithesis
  > the whole point was never the discipline for its own sake, but the ease it's supposed to bring

**practices/practices-of-faith.md**
- **Rewrite** · sociology voice
  > legible to insiders, illegible to outsiders as anything but jewelry
- **Move** · design rationale
  > consistent with a cosmology where nothing is fixed
- **Move** · design rationale
  > fire belongs only to Gratitude's annual burning

## Community

**community/community-layer.md**
- **Move** · justification for the design
  > would contradict Not God's
- **Rewrite** · jargon
  > Money is where informal authority most easily curdles into formal power.
- **Cut** · explains the rules after giving them
  > These aren't rules imposed from outside

**community/rites.md** — the liturgy is good; the framing around it isn't.
- **Move** · planning vocabulary
  > Phase 4 — Four rites of passage.
- **Move** · marketing voice
  > Likely the highest-leverage piece of the plan.

## Philosophy

**philosophy/not-god.md**
- **Move** · defends against a critic; belongs in Keeper notes
  > The honest answer is closer than a flat no.
- **Rewrite** · glib
  > serial numbers filed off
- **Rewrite** · jargon
  > Address doesn't require an external listener with independent will.

**philosophy/relationship-ethics.md**
- **Rewrite** · hedged opening
  > reflecting reasonable cross-domain confidence

## Children and reference

- **children/transmission.md** · **Move** · scholarly scaffolding
  > Mapped to developmental stages (Piaget, Erikson) rather than inventing a separate track
- **children/childrens-edition.md** · **Move** · placeholder on a public page
  > Placeholder — to be drafted.
- **reference/heros-journey.md** · **Move** · editing to-do on a public page
  > soften the Return stage so it is explicitly not about individual glory or triumph

## Tally

| Action | Count |
|---|---|
| Rewrite | 24 |
| Cut | 10 |
| Move | 13 |

The "Move" items are the quickest, because the text is fine and only the location is wrong.
