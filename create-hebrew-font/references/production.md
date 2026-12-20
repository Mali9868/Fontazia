# Build and verify

Run from the skill root with absolute project paths outside the skill. Choose a Python 3 interpreter with FontTools and Brotli (for example check both python3 and /usr/bin/python3). If the skill is supplied as cloud text, use its bundled resources together, keeping the relative scripts and templates paths. Use trusted dependencies and data. Run tests/smoke.py with the selected interpreter after tool changes.

## Editable source

Use native UFO, Designspace or Glyphs tooling for existing masters, variable builds and unencoded alternates. For a new static upright face draw every outline explicitly. Save JSON for scripts/build_font.py. The example illustrates the input format only and has deliberately incomplete coverage.

~~~json
{
  "family": "Demo Text", "style": "Regular", "postscript": "DemoText-Regular",
  "weight": 400, "version": "1.000", "upm": 1000, "ascender": 900, "descender": -250,
  "glyphs": {
    " ": [250, ""],
    "ו": [210, "M55 0V600H103C145 600 155 565 155 535V0Z"],
    "י": [215, "M52 340V600H100Q150 600 150 550V340Z"]
  },
  "features": "languagesystem DFLT dflt; languagesystem hebr dflt; feature kern { pos uni05D5 uni05D9 -10; } kern;"
}
~~~

Map one Unicode character to [advance width, SVG path]. Use font coordinates, y up, origin at baseline. For TrueType draw closed outer contours clockwise and counters in reverse. Use inline OpenType feature text referencing uniXXXX names. Tune kerning based on shaped evidence. Align Regular/Bold naming with 400/700. Use distinct optical family names, unique ASCII PostScript names and a new destination per revision. Preserve original source, features and metadata. The static tool creates a default .notdef and converts curves. It cannot infer a design or generate additional weights automatically.

## Commands

~~~sh
python3 scripts/build_font.py "$PROJECT/regular.json" "$PROJECT/v2"
python3 scripts/check_font.py "$PROJECT/v2/Example-Regular.ttf" "$PROJECT/v2/Example-Regular.woff2" --text '0123456789.,!?()'
python3 scripts/proof.py "$PROJECT/v2/proof.html" "$PROJECT/v2/Example-Regular.woff2" --title 'בדיקת משפחה' --text 'מילים חדשות' --copy 'פסקה מהפרויקט'
~~~

Replace Example-Regular with the source PostScript name. Adapt the text to the required character set. For mixed scripts or symbols add a line with --extra to proof.py, for example --extra 'אבג ABC 0123'. Omit it for a Hebrew-only specimen. For a sketch check only the promised sample using --subset --text 'וי'. For a site include space and U+05D0–U+05EA, figures and all promised punctuation and symbols. Pass actual copy via --text to check additional characters. Run one check per matching exported pair. For TTF-only use --ttf-only. For approved static comparisons supply multiple font paths in order. Embed only permitted files. The proof includes full fonts, so keep it private if sharing is restricted. For variable families create labeled static instances for inspection alongside an actual variable-axis test.

## Anonymous comparison

Choose different original designs with comparable apparent body size. Use a neutral title, sample and fresh words shared by all subsets. A title, filenames or a distinctive logo can give away the intended answer. Use the full proof later to evaluate names, paragraphs and coverage.

~~~sh
python3 scripts/proof.py "$PROJECT/choose.html" "$PROJECT/a.woff2" "$PROJECT/b.woff2" "$PROJECT/c.woff2" --blind --text 'שלום מילים בית סולם' --holdout 'מעיל משאלה'
~~~

The tool requires at least two files for --blind. Choose distinct designs, not different exports of one design. Use new space-separated words for --holdout. It rejects unsupported characters in either sample. It shuffles the designs once per generated file and keeps each numbered label stable. View the first sample, switch to the new words, then reveal names. The same CSS size is used across designs. If body heights vary greatly, also compare optically matched drawings. Names are hidden in the interface only. The HTML contains the original metadata and font files. Only share if embedding and redistribution are permitted.

## Verify

- Interpret nonzero checker exit as a failed check. Inspect warnings. The checker compares metrics, bounds and decomposed drawing commands for required characters across exports. Differences in command order can flag visually equivalent contours. Inspect flagged shapes. Matching commands do not check hinting, substitutions or shaping. Test invalid paths, malformed contours and self-intersections with available font tooling. Run OTS or FontBakery if available. Check names, OS/2, hhea, vertical bounds, character mapping and style links.
- Shape actual logical RTL strings via HarfBuzz or a browser with features off and on. Check missing glyph IDs, marks, kerning, digit direction and bidi transitions. Compare TTF and WOFF2 rendering. Test fallback in the browser font inspector. The HTML checks cmap coverage and warns on missing characters. Inspect actual loading too.
- View the standalone HTML at desktop width and 375px. Exercise the face selector, text entry, size, tracking, dark mode, kerning, outline points and narrow view. Compare 14/16/18 and 32/48/72px. Inspect long copy and a context-specific mockup alongside neutral specimens. For a site include realistic navigation, headline, body and numeric controls. Check line clipping, legibility and spacing after redraw. Never report a browser check that was not performed.
