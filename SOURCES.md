# Sources and licences

Licence status below was read from each project's page on 2026-11-29 (V for the licence label; the full licence file text was read only for langgraph-support-agent).

## Used (permissive licences)
| Source | Licence | What we took | How |
|---|---|---|---|
| ArabAgentSkills/Skills, skill mena-customer-support (github.com/ArabAgentSkills/Skills) | MIT | Rules: no refund, compensation or timeline promises without a policy; never ask for OTP, card, CVV or password; escalate complaints, payment and fraud; do not invent policy or carrier status | Rewritten in our own words, in Arabic. No text copied. |
| Ifazawezk/jalboot (github.com/Ifazawezk/jalboot) | MIT | Ideas: prompt-leak and injection red-team cases; refunds decided outside the model; a person gets the case after failed turns | Own wording and own test cases (X001, X002, X009, X010). |
| Gloria72/langgraph-support-agent | MIT | Idea: support prompts with an escalation case set | Not copied, idea only (cases X005, X002). |
| ameer4wisam/iraqi-arabic-sales-dialogue-dataset | Code MIT, data CC-BY-4.0 (dataset card) | Pattern: answer only from the catalog | Pattern only. No data copied, so no attribution text is required. If we later copy dialogue samples, CC-BY needs credit to the author and a link to the licence. |

## Ideas only, nothing copied (GPL or unlicensed or not checked)
mazbot, promptarabi, awesome-prompts. Not read for copying. Licences were not verified by me.

## Notes
- The ArabAgentSkills skill suggests MSA by default and flags dialect as native-review-needed. Ours mirrors the user's dialect, so that point is not adopted.
- The adapted prompt has no model fact sheet. The current prompt has one. Decide whether to keep it.
- Not tested: the adapted prompt and cases have never been run against a model.
