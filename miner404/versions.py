from .pipeline import Draft, StagePlan, Step
from .prompts import PLAYBOOK

DETAIL_NOTE = (
    " Before anything else, compare the reference photo with the current model for small visible details"
    " that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the"
    " overall shape, proportions, pose and colours as they are."
)

SURFACE_MAP_NOTE = (
    " Give every material that shows a surface pattern, print, grain, weave, speckles, weathering or label in the photo"
    " a calibrated colour map (F.paint(256, ...) or F.mat with explicit color2) on the right face with UVs: on speckled"
    " granite, stone, terrazzo or flecked ceramic, build fine-to-medium multi-scale interlocking crystalline mineral"
    " grains across a warm mid-tone gray matrix (fine black biotite, cream/white quartz, and sparse larger cream/tan/rust"
    " feldspar inclusions) without sparse large black polka-dots on pale stone or flat 50/50 static; use bold contrast"
    " (1.5-1.9) for painted or glazed graphic motifs, deep bark fissures and carved ceramics where deeper glaze pools"
    " inside incised grooves (such as deep emerald-jade in carved V-grooves contrasting with pale cream ridges); use"
    " subtle natural contrast (1.15-1.35) for clean unweathered wood, while reproducing bold dark charcoal/brown"
    " distressed grain streaks on weathered wood where the photo shows them; keep weathered steel-gray hulls in medium"
    " cool steel blue-gray (#8c9aa6-#9aa8b4) with bold irregular rust-orange (#d45b18) patches, and keep foliage leaves"
    " within the photo's natural hue range without exaggerated yellow/black contrast. For crisp straight-edged geometric"
    " motifs (sharp V-chevrons, herringbone, zigzags, diamonds, stars), use piecewise-linear triangle waves (Math.abs)"
    " or segment distances rather than rounded Math.sin waves. Keep a flat color only where the photo shows a plain"
    " smooth surface."
)

FINISH_NOTE = (
    " Set each material's metalness, roughness and unshaded lit local color from the photo: keep separate parts made"
    " of the same stone, wood, metal or fabric (such as a bowl and its base slab) at the same base lightness without"
    " baking curved-wall shadow darkening into darker hex colors. Keep metal where a part looks metallic and gloss"
    " where it shines, and matte where matte. On wet glossy dark liquids (black ink pools #090c10, dark oil, clear"
    " espresso #3b2214), use wet specular gloss (roughness 0.06-0.14, clearcoat 0.85-1.0, metalness 0) with a subtle"
    " convex liquid meniscus seated flush inside a gently dished well (no raised rubber collar) so they catch crisp"
    " specular highlights; on matte golden-tan coffee crema foam (#c89b62-#e4c388) floating around dark espresso"
    " (#3b2214-#4d2d1a, never neutral black), use roughness 0.55-0.70 with rim bubbles, and set cup/mug liquid and foam"
    " fill high near the lip (within ~6-10% of vessel height) so it stays visible in the 15-deg grid."
)

UNDERSIDE_NOTE = (
    " The judge also looks at the object straight on from slightly below, so build the underside as the photo implies:"
    " feet, rims, bases and closed bottoms with real thickness, never left open or missing."
)

RELIEF_NOTE = (
    " Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
    " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo, and give every"
    " board, plate, band, ring, strap and cushion the thickness the photo shows relative to its width. Where the photo"
    " shows chiseled, hammered or low-poly faceted stone or metal, build crisp planar facets (flatShading: true or"
    " stepped faceted contours) rather than smoothing them flat, and keep recessed relief floors noticeably darker"
    " (#101318) behind lighter (#2c313a-#3c424e) carved dark relief walls so patterns read from every low side angle."
)

GLASS_NOTE = (
    " Make crystal-clear colorless glass chimneys, hurricane shades, bulbs and vessels genuinely clear (MeshPhysicalMaterial"
    " transmission 0.88-0.95, ior 1.5, roughness 0.03-0.08, transparent: true, opacity 0.14-0.22, depthWrite: false — never"
    " milky 0.4-0.6 fog) with crisp specular rim lips (opacity 0.28-0.38) so internal glowing filaments shine unobstructed;"
    " keep tinted/frosted glass at opacity 0.38-0.68 and facet cut gemstones with crisp flatShading planar facets. For active"
    " candle/torch flames, nest a bright white-hot inner core ('#fffef4') inside a soft translucent colored outer flame"
    " mantle above a dark wick; for lit woven lamps, keep a compact warm inner bulb core radiating through dense neutral"
    " tan/beige weave without external halos."
)

MARKINGS_NOTE = (
    " Also reproduce every piece of text, number, scale mark and engraving the photo shows, legibly, at the photo's size"
    " and place."
)

HOLISTIC_NOTE = (
    " Inspect all four front close-ups side by side with the photo and the 360-degree grid: resolve every remaining"
    " silhouette, yaw, proportion, attachment, count and signature-detail mismatch while preserving everything that"
    " already matches."
)

PATCH_GUARD = (
    " This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that"
    " exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo"
    " (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit."
)

CHECKLIST_NOTE = (
    " Verify every countable feature in the photo (legs, wheels, spokes, buttons, ribs, windows, handles, prongs, bands,"
    " ornaments) matches the exact count, spacing and attachment in 3D, ensure small silhouetting controls (under-seat"
    " adjustment levers below chair rails, corner tassels, antennas, latches) project clearly into open air (>= 1.5-2.5%"
    " thickness) so they stay legible in the 256px gray grid, and ensure there is no stray floor, wall, pedestal, floating"
    " steam/smoke or bounding box."
)

GRID_DETAIL_NOTE = (
    " Fix the highest-impact remaining front-view and 360-degree grid defects: complete any flat, hollow or missing back,"
    " side or underside, keep every part's true color and texture contrast in the gray grid, and on pale, white, silver"
    " or light-gray objects ensure windows and portholes have dark interiors and crisp frames and panel joints have clear"
    " F.seam or rust contrast so nothing blends into the #808080 gray background. Sharpen fine structural geometry"
    " without removing existing detail."
)

STEP0_CONSOLIDATE_NOTE = (
    " Apply targeted, compact SEARCH/REPLACE blocks (never re-emit the complete module; keep total edit code under"
    " ~7,500 tokens and never remove or simplify working parts). Focus your edits on the highest-impact visual gaps"
    " confirmed by the photo across all four front views and the 360-degree gray grid: complete closed undersides"
    " (visible 15 deg below), real 3D reliefs and chiseled planar facets, layered 3D fur silhouette tufts on mammals,"
    " dense 3D multi-cone conifer needle bursts with jagged broken bark rims and hanging 3D droplets, exact frontal"
    " band-by-band counts of repeated items (including wide-open twin-lobed fruits, stacked hex collars, angled cradle"
    " struts and protruding rear exhaust/bumper attachments), crystal-clear low-opacity glass around bright filaments,"
    " white-hot inner flame cores inside translucent colored flame mantles, warm golden satin brass vs dark gunmetal"
    " steel, wet specular gloss on black ink pools, crisp legible markings, and bold seam/rust contrast against #808080"
    " mid-gray."
)

SURGICAL_POLISH_NOTE = (
    " First verify every flagged note directly against TARGET and discard any note that contradicts TARGET or exaggerates"
    " a smooth transition. Apply at most 4 small surgical SEARCH/REPLACE edit blocks (changing at most ~60 lines total)"
    " fixing ONLY concrete visual defects confirmed by TARGET (active flame inner core, crystal-clear glass or warm"
    " satin brass vs dark gunmetal, faceted gem planes, stacked collars/angled struts, frontal fruit/part counts, 3D"
    " fur/needle tufts, missing/hidden levers or rear attachments, hull fullness, distressed wood or rust/gray-grid"
    " contrast, wet ink gloss, or 34-42 deg 4-wheel vehicle / 16-24 deg stud / 54-60 deg vessel yaw). Never return a"
    " complete rewritten module in this step and never simplify or remove working geometry."
)

TAIL_STEP = Step(
    rewrites=(("gpt-6.2-sol", "xhigh"),),
    fallback=("gpt-6.2-sol", "high"),
    patch=True,
    info=("gate",),
    gate_views=2,
    nudge=PATCH_GUARD + DETAIL_NOTE,
)

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start="proportions", model="gpt-6.3-astra", effort="xhigh"),
    ),
    steps=(
        Step(
            rewrites=(("gpt-6.3-astra", "xhigh"),),
            focus=("shapekc",),
            fallback=("gpt-6.3-astra", "high"),
            patch=True,
            cap=33500,
            info=("gate",),
            nudge=STEP0_CONSOLIDATE_NOTE,
        ),
        Step(
            rewrites=(("gpt-6.3-astra", "medium"),),
            fallback=None,
            patch=True,
            compact=True,
            cap=4500,
            info=("gate",),
            nudge=PATCH_GUARD + SURGICAL_POLISH_NOTE,
        ),
    ),
    draft_keep=1,
    draft_review=True,
    merge_rounds=0,
    fill=0.999,
    render_cap=78,
    keep_dark=True,
    tail=(),
)
