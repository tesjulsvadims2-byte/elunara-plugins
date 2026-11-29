# In-chat archetype reflection — questions and scoring rubric

Original questions written for this plugin (not Elunara's website quiz). Use them exactly as written so results are consistent. Don't add, remove or reword options to steer a result.

## How to run it
1. Send one intro line, then all 8 questions in one message:
   "Eight quick situations. For each, pick the option that sounds most like you. If a second one also fits, add it (e.g. `1A, 2C+E, 3B …`). There are no right answers, and 'none' is fine."
2. Wait for answers. Accept any format: letters, numbers, or their own words.
3. Score with the rubric below. Show the tally and the reasoning.
4. Present the result in the output format at the end.

If the user gives free text, map it to the closest option and say so ("I read 'I'd fix it myself' as 2B"). If an answer doesn't map, score it as "none" (0 points).
If the user answers fewer than 6 questions, score what you have, say the result is tentative, and offer to finish.

## The 8 questions

**1. You have a free Saturday with no plans. What pulls at you most?**
- A. Going somewhere new: a trail, a town, food I've never tried
- B. Making something: writing, cooking, building, drawing
- C. Unhurried time with someone I'm close to
- D. Checking in on someone who's having a hard week
- E. Reading or going deep into a topic I'm curious about
- F. Getting people together for something fun and a bit silly

**2. A group project is going badly. Your first instinct?**
- A. Take charge: make a plan, give out roles, set deadlines
- B. Take on the hardest part myself and push through
- C. Keep everyone getting along and make sure nobody feels left out
- D. Question the whole approach; maybe the brief itself is wrong
- E. Look for the one clever change that would turn it all around
- F. Stay hopeful and remind everyone it'll work out

**3. Which compliment would mean the most to you?**
- A. "You make people feel safe."
- B. "You're so brave."
- C. "You see what others miss."
- D. "You're so original."
- E. "You light up the room."
- F. "You're real. No pretending."

**4. Which of these would feel worst?**
- A. Being stuck in the same place and routine for years
- B. Things falling into chaos while I'm responsible
- C. Feeling unwanted by the people I care about
- D. Being powerless while something unfair carries on
- E. Getting blamed or in trouble for something I did wrong
- F. Having big potential and never using it

**5. Under pressure, which habit sounds most like you?**
- A. I research and think until I'm sure, sometimes too long
- B. I make a joke or find a distraction
- C. I tighten control and do it myself
- D. I go along with what everyone else wants
- E. I look for a way out or a fresh start somewhere else
- F. I tell myself it'll sort itself out

**6. A friend asks for advice about a hard choice. You most likely…**
- A. Help them see the bigger picture and a new way to look at it
- B. Ask what they really care about deep down
- C. Encourage them to stop waiting and act
- D. Tell them to ignore what others expect and do it their way
- E. Offer to help with the practical stuff so it feels lighter
- F. Help them come up with options nobody has suggested yet

**7. What do you most want more of in your life?**
- A. Freedom to go my own way
- B. Simplicity and peace
- C. Closeness and connection
- D. Fun and lightness
- E. Influence to make real change happen
- F. Stability and order

**8. Which trap do you recognise in yourself?**
- A. Polishing things so long they never get finished
- B. Saying yes to everyone, then quietly resenting it
- C. Overworking to prove I can handle it
- D. Knowing a lot but not acting on it
- E. Fighting rules even when they'd actually help me
- F. Shrinking my plans so I don't stand out

## Answer key
| Q | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 1 | Explorer | Creator | Lover | Caregiver | Sage | Jester |
| 2 | Ruler | Hero | Everyman | Rebel | Magician | Innocent |
| 3 | Caregiver | Hero | Sage | Creator | Jester | Everyman |
| 4 | Explorer | Ruler | Lover | Rebel | Innocent | Magician |
| 5 | Sage | Jester | Ruler | Everyman | Explorer | Innocent |
| 6 | Magician | Lover | Hero | Rebel | Caregiver | Creator |
| 7 | Explorer | Innocent | Lover | Jester | Magician | Ruler |
| 8 | Creator | Caregiver | Hero | Sage | Rebel | Everyman |

Each archetype appears exactly 4 times, so no archetype has a head start.

What each question looks at (use this in the "why" explanation):
- Q1 and Q7: what you're drawn to (desire).
- Q2 and Q6: how you act and help (strategy).
- Q3: what you want to be seen for (gift).
- Q4: what you most want to avoid (fear).
- Q5 and Q8: what happens under pressure (shadow).

## Scoring
1. First pick on a question = **2 points** to its archetype.
2. Optional second pick on the same question = **1 point**. Ignore any third pick.
3. "None" or an unmappable answer = 0.
4. Add up per archetype (maximum possible is 16).
5. **Leading** = highest total. **Secondary** = second-highest total.

Tie-breaks (apply in order):
1. More first picks wins.
2. Still tied: the archetype chosen on Q5 or Q8 (pressure questions) wins, because pressure answers tend to show the pattern most clearly. If each was chosen on one of them, go to step 3.
3. Still tied: call it a **close blend** and ask one tie-breaker: show both core desires side by side (from `archetypes.md`) and ask "Which of these matters more to you right now?" Use their choice as leading.

Ties for **secondary** place: apply tie-breaks 1 and 2; if still tied, name both as secondary influences (no extra question).

Result strength (say it plainly):
| Situation | How to describe it |
|---|---|
| Leading ≥ 6 and at least 3 points above secondary | "A clear lead" |
| Gap of 1–2 points | "A close blend": present both as equally worth reading |
| Leading ≤ 4 (answers spread widely) | "No single lead": show the top three and suggest reading their profiles to see which fits |

Also note the **group** (Ego / Order / Social / Freedom) if 3 or more first picks fall in one group: "Most of your answers sit in the Freedom group: a drive for a freer life."

## Output format
Keep it tidy and phone-readable.

```
Your reflection result
Leading: Sage (7) · Secondary: Explorer (5) · close blend? no
Why: 1E and 3C point to Sage's love of understanding; 5A and 8D show its pressure habit (thinking instead of acting). 1A and 7A point to Explorer's need for freedom.

Sage at its best: clear thinking, seeing patterns.
Its shadow: analysis paralysis; may push away feelings and gut sense.
With Explorer: you may research a path at length, then leave it for a new option before testing it.
One step this week: turn one thing you've been researching into a 30-minute test.

This is a lens to test against your experience, not a personality test result.
```

Then one optional next step (e.g. "Want 5 shadow-work prompts for your Sage side?"), or the permission question from `product.md` if all its conditions are met. Never both.

If the user says the result doesn't fit: agree that it's their call, show the next two highest archetypes, and offer their profiles. Don't argue the result.

## What not to do
- Don't call it a test score, a diagnosis, accurate or scientific.
- Don't say "you are" a type forever. Say "your answers lean toward".
- Don't ask for birth date, age, name or anything outside the 8 answers.
- Don't use Elunara's website quiz questions here.
