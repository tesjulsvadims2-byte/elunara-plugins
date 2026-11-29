# Method — the exact steps

Follow these steps the same way every time. No script is needed; the logic is simple enough to do in chat.

## 1. Gather candidates

### List route
1. Show the 40 values from `values.md`, grouped, names only.
2. Ask: "Pick every value that feels true for you, not what you think you should value. Aim for about 10–15."
3. Keep the order the user names them (people tend to name the strongest first). Own words are fine.

### Story route
Ask the three prompts, one at a time (or all at once if the user prefers):
1. **Proud moment:** "Think of a time you felt proud, or most like yourself. What was happening?"
2. **Angry moment:** "Think of a time you felt angry or frustrated. What line was crossed?" (Anger often marks a value that was stepped on.)
3. **Envy moment:** "Whose life, or part of a life, have you envied? What exactly did you envy?" (Envy often points to a value you're not living yet.)

For each story, name 2–3 candidate values from `values.md` (or the user's own word) with a few words of why: "Standing up for your colleague → Justice, Courage." Order the candidates by how often they came up across stories, then by story order. Ask the user to confirm, remove or add. Optional fourth prompt if fewer than 5 candidates: "What do you do without anyone asking you to?"

## 2. Narrow to 5

Let n = the number of confirmed candidates.

| n | What to do |
|---|---|
| fewer than 5 | Help add: show the groups they haven't picked from and ask for 1–2 more, or keep fewer if they insist. |
| exactly 5 | Skip to the swap check. |
| 6–10 | Trade-off round (below). |
| more than 10 | First cut to 10: "Which of these could you set aside for a year and not miss much?" Remove until 10 remain. Merge near-duplicates first if the user agrees (e.g. Love + Family). Then the trade-off round. |

### Trade-off round (6–10 candidates)
- Number of questions = n − 5. Each question removes one value.
- Take the last 2 × (n − 5) values in the user's order. The values before them are kept automatically.
- Pair them in order within that set: its 1st with its last, its 2nd with its second-to-last, and so on (this pairs earlier picks with later ones). With 10 candidates: 1–10, 2–9, 3–8, 4–7, 5–6. If a pair is from the same group in `values.md`, swap the second value with the next pair's second value if that leaves no same-group pair; otherwise keep the original pairs.
- Ask each pair as a concrete trade-off, one or two per message:
  "If you could honour only one this month: **Freedom** or **Security**?"
  Vary the frame to keep it real: "this month", "in your next big choice", "on a hard day".
- The chosen value stays; the other goes to the "set aside" list.
- Example with 10: keep none automatically, five pairs, five winners.
- Example with 7: keep the first 3, two pairs from the last 4.

### Swap check (always, once)
Show the 5 kept and the set-aside list: "Does any set-aside value feel more like you than one of these 5? You can swap one." Allow at most one swap. Then order the top 5 by asking: "Which one would you protect first?" (one question; the rest stay in their current order).

### Short mode
If the user wants it quick: they pick 5 directly from the list, then the swap check is skipped. Give the profile card.

## 3. Own-words definitions
For each top value, one line in the user's words: "Freedom = choosing my own hours." Draft from what they said (stories, choices) and ask them to edit. If they skip, use the one-line definition from `values.md` and mark it "(starter definition)".

## 4. Alignment check
Ask for a 1–10 score for each value in three areas:
- **Work or study** (for students: school)
- **Relationships** (family, friends, partner)
- **Time use** (how your week is actually spent, including free time)

Prompt: "How much does each value show up right now? 1 = hardly at all, 10 = fully. Quick format is fine: Freedom 7 4 6."

Compute:
- **Value average** = mean of its three scores, one decimal.
- **Area average** = mean of the five scores in that area, one decimal.
- **Bands:** 8–10 lived · 5–7 partly lived · 1–4 large gap.

If the user gives only one score per value, use it for all three areas and say so.

## 5. Biggest gap (the rule)
1. The biggest gap is the **lowest single score** (value × area).
2. Tie: choose the value the user ranked higher in the top 5.
3. Still tied: area order work/study → relationships → time use.
4. If every score is 8 or more: say so plainly, and use the lowest score anyway as a "keep it lived" action.

(This mirrors the idea of comparing importance with how lived a value is: top-5 values are high importance by definition, so a low score is a gap.)

## 6. One action this week
The action must be:
- **Small:** about 20 minutes, or one conversation, or one boundary.
- **In their control:** doesn't depend on someone else saying yes.
- **Specific:** what, and which day.
- **Checkable:** "done when" is something observable.
- **Reversible:** no big life moves. For relationship or job gaps, the action is a small step like a conversation, a note, or one protected hour, never leaving or quitting.

Offer one action, and one smaller back-up version in case the week is hard. Example:
> Freedom × time use = 3. Action: block Saturday 9–10 am for something only you choose. Done when: the hour happened and you wrote one line about how it felt. Smaller version: 15 minutes on Sunday.

## 7. Values in tension
If two top-5 values form a pair in `values.md`, name it, say it's normal, and give the "one way to hold both" line. If the user describes a pull between two values not in the table, use the same pattern: both matter → they compete for time or choices → one practical way to hold both (a floor, a season, or which one leads where).

## 8. Decision helper (optional, user-led)
Use only when the user brings a decision.
1. Restate the decision as 2–3 options (include "keep things as they are" if relevant). Don't add options the user rejects.
2. For each option, ask the user (or draft and let them correct) how it would serve each top-5 value: **−2** works against · **−1** a little against · **0** neutral · **+1** a little for · **+2** strongly for.
3. Show a table and the total per option. Point out which value each option would cost.
4. Close with 2–3 reflection questions, for example: "Which cost could you live with for a year?", "What would you need to know before deciding?", "Is there a third option that protects your top value?"
5. Say plainly: "The totals are a lens, not a verdict. You decide."

Never declare a winner as advice. Never say "you should leave / quit / stay / break up". For medical, legal or financial decisions, help them see the values involved and suggest a qualified professional for the decision itself. If the decision involves safety (harm, abuse, threats), set the tool aside and point to support.
