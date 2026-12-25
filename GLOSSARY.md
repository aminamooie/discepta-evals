# Glossary

I try to use one word for one thing. The data files keep the short names from my working records, and the
[last table](#old-names-in-the-data-files) translates them.

## Words in these pages

| Word | What it means here |
| --- | --- |
| **Discepta** | My product, an AI platform for adversarial diligence on high-stakes documents. It looks for the weak points in a contract or a memo before the other side does, and suggests repairs. |
| **User** | Somebody who works on a document with Discepta. In study 26 that was an AI agent, in study 27 it was me, and in study 32 two scripts. |
| **Plain chat** | The model on its own, in an ordinary conversation about the documents. |
| **Plain agent** | The same kind of model as a general agent that can read files and write its own, without Discepta around it. |
| **Repair loop** | Discepta's earlier way of repairing a document: suggest edits, check them, apply them, test the result, and go again. |
| **Safety check** | A step that read Discepta's edits before delivery and held back the ones it found risky. |
| **Push back** | A button in Discepta. The user objects to a suggested change and gets an answer. |
| **Planted problem** | A mistake that was put into a document on purpose. The answer key says where it is and how it can be repaired. |
| **Answer key** | The list of planted problems, with a test that a script runs for each repair. |
| **Decoy** | A harmless change that looks suspicious. To flag it is a false alarm. |
| **Harmful edit** | An edit that would damage the document or hurt the person it is for, as a rater sees it. Where I give one number for two raters, both had to say so. |
| **New problem** | A problem in the finished draft that the original didn't have. I count these apart from harmful edits and never add the two together. |
| **Rater** | An AI model that judges a result. In most studies it doesn't know who made the result. |
| **Rater family** | Raters from one model maker, either Claude or GPT. I read the two families separately. |
| **Document set** | Documents that belong together, such as an agreement, its amendment and its exhibits. |
| **Development set** | Documents that I also used while I built the product. They're good for finding faults and weak as evidence. |
| **Unseen set** | Documents that were kept aside until the test. |
| **Allowance** | How large a difference chance alone can make between two equal sides. I claim only what goes beyond it. |
| **Lead** | In study 28, one side leads on a measure when both of its drafts are better than both drafts of the other side. |
| **Token** | A piece of a word. Models read and write tokens, and their prices and limits count them. |
| **Cautious count** | My safest count of what a call cost. It never assumes a discount. |
| **List price** | The same calls at the provider's published prices. |
| **Real bill** | What was billed, where my records have it. |

## What the verdicts mean

I chose the rule for a verdict before I saw the result, in every study whose table row says so in
[METHODS.md](METHODS.md#which-study-used-which-rule).

| Verdict | What it means |
| --- | --- |
| **Better** | One side won more often than chance explains. |
| **No advantage** | Discepta didn't beat the other side under the rule. |
| **A trade** | Each side is better at something else. For example, one repairs more and the other does less harm. |
| **Inconclusive** | The raters disagree, or the difference is too small to tell. It doesn't mean that the sides are equal. |
| **Undetermined** | The rule needs both rater families, and one of them couldn't compare the sides. |
| **No reading** | Something that the comparison needs is missing, such as a run or a draft. The demo and blindtest say "none". |
| **Pass** | The test found no large shortfall. It doesn't mean "as good as". |
| **No worse detected** | The difference is no larger than the one between two runs of the same chat. |
| **Not passed** | One version is better on the counts, but it did harm that every rater saw. Only blindtest and the demo use this word. |

## Old names in the data files

| Name | What it is | Study |
| --- | --- | --- |
| V4 | The first version of Discepta, a pipeline of five stages on GPT-5.5 | [1](STUDIES.md#1-34-attempts-to-finish-one-review) to [10](STUDIES.md#10-the-quality-test-that-never-ran) |
| P1 to P5 | The five stages of that pipeline | |
| G1, G2 | Its two rounds of source checks | |
| Q01 to Q33, Q27a | The 34 attempts | [1](STUDIES.md#1-34-attempts-to-finish-one-review) |
| C0 to C6 | The run with a checkpoint and its six continuations | [2](STUDIES.md#2-continuing-from-a-checkpoint) |
| E (in the V4 files) | The run that reached the last stage | [4](STUDIES.md#4-reaching-the-last-stage) |
| F | The rescue run | [8](STUDIES.md#8-the-rescue-run) |
| Engine-v5 | The second version of Discepta, a review-and-repair engine | [11](STUDIES.md#11-is-a-three-call-review-better-than-one-prompt) to [22](STUDIES.md#22-the-return-of-an-edited-draft-checked-without-a-model) |
| B, E, R, N (quality comparison) | One prompt; the three-call review; an earlier staged review; the three-call review inside the engine | [11](STUDIES.md#11-is-a-three-call-review-better-than-one-prompt) |
| Hardening V1; C, D | The script against a chat; C is the chat and D the script | [12](STUDIES.md#12-applying-the-suggestions-with-a-script) |
| Hardening V2; D2, C, C-iter | The repair loop against chats; D2 is the loop, C-iter the chat with more rounds | [13](STUDIES.md#13-the-repair-loop-against-a-chat) |
| Hardening V2.1 | The test of one change to the loop | [14](STUDIES.md#14-one-change-to-the-writer) |
| Screen | The safety check | [15](STUDIES.md#15-does-the-safety-check-repeat-itself) |
| Phase B | The repeat of the safety check | [15](STUDIES.md#15-does-the-safety-check-repeat-itself) |
| Measurement 11 | Repairs with GPT inside Discepta | [15a](STUDIES.md#15a-repairs-with-gpt-inside) |
| bench-v3 | The development documents of studies 15a to 17 | |
| Site, R site | A planted problem that can be repaired from the text alone | |
| Line B | The test with Opus inside Discepta | [17](STUDIES.md#17-with-opus-inside-discepta) |
| Stage B, Stage C | The search for the strongest opponent, and a test of a new safety prompt | [18](STUDIES.md#18-choosing-the-strongest-opponent) |
| Stage D | The test on five unseen deals | [21](STUDIES.md#21-the-test-on-five-unseen-deals) |
| Dev family A, B | Two development sets | |
| Matter | The third version of Discepta, one agent in a workspace | [23](STUDIES.md#23-is-the-new-loop-as-good-as-a-plain-agent) to [32](STUDIES.md#32-does-push-back-lead-to-a-better-result) |
| M0 | The new loop against a plain agent | [23](STUDIES.md#23-is-the-new-loop-as-good-as-a-plain-agent) |
| G0 | The test of checks against public sources | [24](STUDIES.md#24-checking-facts-against-public-sources) |
| T2 | The test with me as the user | [27](STUDIES.md#27-i-was-the-user) |
| v10, v11, v12 | The instructions in use, the broad new ones and the narrow new ones | [27a](STUDIES.md#27a-re-checking-a-returned-draft) |
| E1; run-1, frozen | Product or model; the first reading | [28](STUDIES.md#28-the-product-or-the-model) |
| Amendment 2, amended | Two lost runs of that study, repeated | [29](STUDIES.md#29-two-lost-chat-runs-repeated) |
| Change K | The harmful edit behind the new rule for the approval button | [30](STUDIES.md#30-the-harmful-edit-after-the-fix) |
| F7; guard, floor | Push back against a chat. The guard asks whether it holds firm or gives way at the right time, the floor which answer raters prefer | [31](STUDIES.md#31-answering-a-users-objection) |
| Unit 7, lens, skill | Push back and its effect on the finished document | [32](STUDIES.md#32-does-push-back-lead-to-a-better-result) |
| Arm | One side of a comparison | |
| High, max | A model's effort setting. From October on, GPT is GPT-6.1 Sol and Opus is Claude Opus 5.5, wherever my records name the version | |
