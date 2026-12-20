# Would a designer choose this face?

## Aim for a real commission

Start with the design decision. Which familiar type would a designer usually reach for here, and what can the original do better on this particular line or paragraph? An effective answer is visible in the letters. A memorable shape without a convincing use is still a sketch. A reliable but interchangeable result needs a more specific idea.

- Draw a plausible restrained baseline next to a riskier idea. Choose one detail that can survive the entire family. Draw the same word three ways by increasing the strength of that detail, then bring it back to the last point where reading and rhythm still work. Treat this as refinement within one design direction.
- Prove the idea without the most conspicuous glyph. Try an ordinary word that a designer did not art-direct. Show a difficult pair, repeat a word and render it smaller. Correct interruptions in white space before reaching for decoration.
- Judge against the real alternative under equal conditions. Where possible include a permitted, credible existing face of similar weight and purpose as a control. Keep the control outside the original design and its deliverables. If only original directions are available, describe it as a comparison among those options.
- Shortlist only if you can point to a concrete benefit over the alternative, the weakest word has been addressed and the reason for choosing the design survives in new material. Preserve the strong trait while redrawing. Judge long text with a paragraph at actual size in addition to the cards.

## Run the blind test

For an open comparison of working alternatives, produce two cards in addition to the working proof. Skip extra deliverables when the user asks for a prompt, text-only critique or a single constrained result. Use a neutral Hebrew UI font distinct from the candidates. Use cleared sample text suitable for the actual application, comparable darkness and at least two directions. These cards are a quick screen. Keep the full technical proof for actual-size checks.

From the skill directory, choose Python with FontTools, Pillow with RAQM and Brotli for WOFF2. Run [designer_test.py](../scripts/designer_test.py) with absolute paths and a new destination. Substitute actual paths in this example.

~~~sh
python3 scripts/designer_test.py "$PROJECT/choice-v1" "$PROJECT/a.ttf" "$PROJECT/b.ttf" "$PROJECT/c.ttf" --ui "$UI_FONT" --text 'בית מילים' --holdout 'מעיל משאלה'
~~~

1. Check both renders for clipping, comparable visual weight and size, RTL and clear labels. The tool estimates Hebrew body height from the main strokes of ם when present or the median of other full-height letters. Include ם if appropriate. The two orders are randomized independently and can coincide by chance. It does not align perceived weight. If rendering is unavailable, use anonymous vector sheets following the same procedure.
2. Give the reviewer only round-1.png initially. Describe the job in one sentence. Do not reveal which is new, cost, authorship or expected reaction. Ask for a choice or none, a reason to use it and the strongest reason to pass. Record the unprompted answer. Do not hint that a compliment is expected.
3. If they chose one, put the first card away and give the same reviewer round-2.png. It uses new words, a separate order and letter labels. Ask which one they recognize and what gave it away. Allow an uncertain response. This second question is part of the same review. Start a fresh subagent on the next revision.
4. Consult private-key.json only after the answer. It maps first-card numbers to second-card letters, names and 1-based input positions. Keep it separate from the two raster cards. The interactive proof has an independent numbering scheme. Never use its numbers to decode these cards. Do not send files to anyone outside the workspace without authorization.
5. Record selection, recognition and reservations separately. A correct guess can be chance. If the face is chosen but forgotten, strengthen a recurring trait on ordinary letters. If it is recognized but rejected, address the named obstacle to use before adding more personality. If it loses to the control, identify which visible property would justify switching. If none is chosen, revisit the concept. For a positive result stress-test longer, harder content.
6. After the anonymous rounds, put each finalist in the same realistic layout at the intended size. For a headline in a narrow layout, hold the surrounding copy and available width constant. Check wrapping, collisions and visual competition with body copy. Compare the line at its actual narrow viewport width, not just zoomed in on a card. Do not report an in-context pass if this check was unavailable.
7. Treat an AI review as internal critique. A designer's voluntary request for the font or a concrete plan to use it is useful human feedback only when it actually happened. Report the scope and limits. Never turn a single answer into a price, a sales forecast or general approval.
