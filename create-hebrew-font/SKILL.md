---
name: create-hebrew-font
description: Design original Hebrew fonts for any medium or audience, refine and extend sources, critique specimens, repair and audit typography, create TTF/WOFF2 and interactive RTL proofs. Use for יצירת פונט, עיצוב גופן, פונט למותג, פונט פרימיום, פונט ייחודי, פונט וואו, מבחן הכיסא, האם יפלו מהכיסא, ביקורת עצמאית על גופן, מבחן בחירת פונט, שיפור פונט, ניקוד, הוספת משקלים, ביקורת טיפוגרפית, איך הפונט בתמונה, השוואת סקיצות, מה חסר בגופן, בדיקת גופנים or continuing a specified type design. Exclude routine CSS and selecting existing fonts.
---

# פונטזיה

Answer in the user's language, normally clear Hebrew, without emoji. Honor the requested deliverable and stage. If asked for a prompt, supply a ready-to-use prompt. If asked to create a font, draw, build, verify and deliver it. State what was actually tested. Keep internal critiques short and evidence-based.

## Independent review is part of every round

AI review can support technical checks and comparisons. For a professional judgment on a typeface, ask designers who know the intended field, because each use has its own rules for readability, spacing, hierarchy and character.

Before delivering any substantive work, follow [independent review](quality-control/independent-review.md). Actually launch a fresh subagent for a second opinion on each round, including the first draft, critique, prompt, revised design and final result. When a professional judgment is requested, launch a second fresh subagent with a field-specific brief as well. The general reviewer checks evidence, shaping and readable form. The field-specific reviewer checks whether the design fits the intended use, audience and conventions of that field. A single review can cover several alternatives in one round. Give each reviewer the brief and inspectable work without your preference. Wait for specific strengths, weaknesses, priorities and a verdict that can reject all options. Check the evidence, preserve the strongest feature and address supported defects. Review each changed design again. Never present self-review or an AI subagent as a designer's opinion. When delegation is unavailable, disclose that and give a provisional self-review. A delegated reviewer must not launch another reviewer.

## Always run the impact test (מבחן הכיסא)

Run the [impact test](quality-control/impact.md) in every independent review, including refinements and exports. Record first impressions, recognition and actual use. Report a candid verdict or mark untested. Preserve brand constraints.

## Check line rhythm and optical spacing

At each prototype, revision and final proof, apply the [line rhythm check](quality-control/review.md#line-rhythm-check) at the intended size. Ask reviewers to locate any jump in height, weight or spacing and identify the distinctive feature worth preserving. For a critique, report only what the supplied material supports.

## Design standard

Read [studio process](design-styles/studio.md) for creation, major redesign, visual direction and requests for a striking professional typeface. Apply it by default, even when the user does not mention premium quality. Define a specific use for which a designer would actively choose this face over a familiar alternative. Set an original, recognizable idea that works in unfamiliar words and survives at the intended size. A checklist or technical pass cannot substitute for a convincing drawing. If all options look generic, change the underlying shapes and redraw before recommending one. Keep subtle text designs subtle. Respect an intentionally familiar style when requested.

For a visual comparison use anonymous labels, the same text and a second set of unseen words. Read the [selection guide](quality-control/selection.md) for a real-world choice and redraw strategy. Use the [interactive proof](scripts/proof.py) with --blind and --holdout for working fonts. Reveal the names only after judging the alternatives. For an outside designer’s choice or a recognition test use [separate review cards](scripts/designer_test.py) with the procedure in that guide. For exact repairs preserve the intended design.

## Choose a mode

| Intent | Scope |
|---|---|
| Create | Draw an original family for the requested use. |
| Brand | Derive a brief and signature from the brand, then test distinctive words and unseen words. |
| Experimental | Explore unusual skeletons and rhythms within an explicit readability target. |
| Refine | Compare against the original, preserve successful traits and redraw weaknesses. |
| Extend | Add requested scripts, glyphs, optical sizes or weights. Check existing text for regressions. |
| Repair | Reproduce the reported failure, isolate the cause and change only affected elements. |
| Critique | For an image, font or comparison, follow [critical review](quality-control/review.md). State what is missing, what hurts the intended use and which change to make first. Leave files untouched. |
| Audit | Inspect actual sources and exports, separate technical defects from design judgments and report release blockers. |

Combine modes only as needed. Never demand a questionnaire or restart a settled design. Use only information tied to the current request. Carry prior decisions forward for an established continuation or when explicitly requested. Ask one focused question at a time when a missing decision materially affects work. For an exact revision locate the editable file or previous font, preserve the original and use a versioned output folder. Request missing sources if needed. Use a screenshot for visual evidence only. Label any fresh interpretation.

For a review, inspect the supplied image or specimen directly. Start with a candid verdict. Give the strongest recommendation even if none of the options is ready. When asked “ועכשיו?” revisit the previously identified issue before reporting new ones. Do not infer a price, origin, license or level of professionalism from a screenshot. Explain the visible traits that create the impression instead.

## Work in stages

1. **Profile.** For each new design, use the [blank brief](projects/brief.md) to identify the reading task, audience, medium, size and coverage. Brand identity is optional. Keep filled briefs and reference files with the design sources, outside this skill. For a request without context, use neutral Hebrew samples and label any assumptions.
2. **Research and design.** Read [style directions](design-styles/directions.md) for new designs and market comparisons. Derive two or three repeatable visual decisions. Apply [Hebrew drawing practice](references/drawing.md) before drawing. Use original outlines and record provenance. Respect source and embedding permissions.
3. **Sketch economically.** For a new open brief make three visibly different sketches using the same 8–12 representative letters and sample words, black on white. Use real vector drawings or working subsets with explicit coverage. Compare the same words at equal sizes. Prefer short words made from the subset. Describe why each suits the intended use. When the user wants to choose, deliver the proof and await selection. For an end-to-end build select a route that clears the design tests and continue. Skip redundant directions when a style is settled.
4. **Prototype.** Complete one Hebrew weight first. Test letters in new words and a paragraph. Review as a critical designer using [quality review](quality-control/review.md), fix the highest-impact issues and recheck. Choose weights and optical sizes for the requested hierarchy. For example, test a reading cut and a headline cut when both matter. Expand only to the requested scope. Keep each stage reproducible so future revisions can resume.
5. **Engineer.** Read [build and tests](references/production.md). Use [the static builder](scripts/build_font.py) for original editable paths or the appropriate native source tools. Validate each matching pair with [the checker](scripts/check_font.py). Generate a self-contained comparison with [the proof generator](scripts/proof.py) and [its template](templates/proof.html). For tool changes run [smoke tests](tests/smoke.py). For review cards also run [card tests](tests/selection.py) with a neutral Hebrew UI font path as the argument. Inspect renders and actual shaping, fix issues and verify again. A technical pass cannot establish design quality.
6. **Deliver.** For a build provide the requested fonts, editable sources, build instructions, standalone proof and concise coverage and test notes. Include an original/updated comparison for revisions when possible. Distinguish drafts, known limitations and unrun checks. Never claim verified uniqueness, prices, legal clearance or unsupported coverage. For reviews limit the answer to the requested judgment and evidence.
