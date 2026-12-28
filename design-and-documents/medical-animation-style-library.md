---
title: Medical video style library
---

# Medical video style library

Supplied on 23 December 2026. Timings describe that project's edits. The pharmacology was checked against the linked sources on the same day; see [Pharmacology check](#pharmacology-check). The modern-design suggestions below are synthetic starting points added on 28 December 2026, not source-verified medical claims. [Design and documents](README.md)

Use this guide to choose the look, motion, and format for your next video. Pick an option for the decisions you care about. The suggested starting points reflect the preferences established in the mirtazapine project and can be adapted to a new topic.

[Choose a direction](#choose-a-direction) · [Modern design directions](#modern-design-directions) · [Plan the scene](#plan-the-scene) · [Art direction](#art-direction) · [Movement and timing](#movement-and-timing) · [On-screen text](#on-screen-text) · [Sound and export](#sound-and-export) · [Fill-in brief](#fill-in-brief) · [Previous videos](#previous-videos)

## Choose a direction

Pick a visual direction, then choose individual details from the sections below. The examples name clips from the original project; the video files are not stored in this library.

| If your next video is about… | Choose this direction | Suggested first choices |
| --- | --- | --- |
| A mechanism the viewer should be able to repeat | **Responsive cutaway** | Curved side-on view, distinct receptor shapes, one highlighted pathway at a time, short status labels. Mechanism example (`mirtazapine-alpha2-mechanism-ar.mp4`) |
| The path a molecule takes after release | **Cinematic close-up** | Curved bilayers, slight camera drift, shallow background focus, and one trackable ligand. Path animation example (`mirtazapine-alpha2-synapse-ar.mp4`) |
| A short introduction to a receptor or signal | **Minimal diagram** | One uncluttered cutaway, clear outlines, restrained color, and a single interaction. [Minimal diagram record](#1-minimal-synapse-diagram) |
| A process where anatomy matters throughout | **Soft 3D diagram** | One wide view of the terminal, shaded cell contours, and motion anchored to the relevant structures. Soft 3D example (`mirtazapine-alpha2-3d-ar.mp4`) |
| The look of the supplied reference | **Matte side-on** | Horizontal framing, muted shades, soft backgrounds, and gentle docking cues. Reference (`IMG_4546.mp4`) · Matte side-on example (`mirtazapine-alpha2-matte-ar.mp4`) |

**Suggested starting direction for this series.** Responsive cutaway with navy atmosphere, clearly curved membranes, rounded receptor lobes, recognizable molecular scaffolds, and a stable camera. Keep the 1.5× action timing and pace the Arabic captions independently.

## Modern design directions

These optional directions are for a new visual treatment, not a replacement for the anatomy, causal order, evidence, or accessibility rules in this guide. Choose one coherent direction and keep the same visual language across scenes.

| Direction | Visual recipe | Motion recipe | Best for | Watch for |
| --- | --- | --- | --- | --- |
| **Soft editorial glass** | A restrained gradient background, frosted caption panels, fine borders, and soft shadows. Keep the diagram itself sharp and the text on a solid panel. | Use short opacity fades and a slow, single camera drift. Avoid bouncing cards or repeated pulsing. | A polished introduction where a few structures need clear separation. | Blur and transparency can reduce contrast; test the actual caption background and smallest text. |
| **Clean schematic** | Crisp outlines, a quiet grid, generous spacing, and one accent color. Use rounded but not excessive corners. | Animate only the active pathway or state change; use straight cuts between labeled views. | Mechanism explainers where precision matters more than cinematic depth. | Do not let decorative grids or shadows compete with leader lines and molecule shapes. |
| **Cinematic depth** | Soft background haze, a cool rim light, and two or three depth cues. Keep the binding pocket and labels in focus. | Use a slow push-in for an establishing shot and lock the camera during the key interaction. | A wide anatomical view that benefits from atmosphere. | Avoid shallow focus on the structure being explained and avoid motion that hides the causal sequence. |
| **Light editorial** | A light neutral background, dark text, muted surface cards, and a single saturated accent for the active element. | Use gentle fades and short highlights; keep the ending on a readable summary card. | Presentations and lighter-brand contexts. | Check contrast in both the illustration and caption areas; a light palette is not automatically accessible. |

### Synthetic modern preset

Use these values only as a starting point for a new design; they are not the source project's palette or a medical standard.

| Role | Synthetic value | Application |
| --- | --- | --- |
| Background | `#0B1220` | Deep neutral backdrop with a restrained gradient |
| Surface | `#111C2E` | Caption panel or card, kept opaque enough for readable text |
| Primary | `#67E8F9` | Active pathway or key structure |
| Accent | `#FBBF24` | One secondary emphasis, used sparingly |
| Primary text | `#F8FAFC` | Titles and captions on the surface |
| Muted text | `#94A3B8` | Secondary labels, never the only status cue |

A coherent starting system uses an 8 px spacing grid, 20–28 px corner radii, fine borders, and one accent. Use roughly 200–350 ms opacity changes and 400–700 ms camera moves with ease-in-out timing. Avoid rapid flashes, continuous spinning, and decorative movement that does not explain an event. Provide a static summary card or storyboard alternative when reduced motion is needed.

## Plan the scene

| Decision | Options to choose | Suggested starting point |
| --- | --- | --- |
| Main takeaway | Identify a structure · Follow one molecule · Explain an effect · Show two mechanisms | Write one sentence that names the action and what follows. Build the first scene around that sentence. |
| Opening | Establish the baseline · Begin with anatomy · Lead with a question · Show a short preview | Start with the untreated baseline when the action depends on introducing a drug later. Reserve a preview for a clearly labeled opening. |
| Scene scope | One continuous synapse · A cut to a second synapse · A close-up inset · A short recap | Hold the same view until the current outcome is visible. Label a new cell or tissue as soon as the view changes. |
| Where to show the explanation | Caption below the scene · Short callout at the point of action · One small inset | Pair the caption with just one local label for the event currently visible. |
| Ending | Summarize the event order · Hold on the outcome · Offer a brief mechanism comparison · End on a labeled diagram | Give viewers one line they can remember. Add a comparison only when it serves the topic. |

### Choose how to show cause and effect

| Event | Visual options | Suggested treatment for a drug mechanism |
| --- | --- | --- |
| Baseline | A few molecules in motion · A brief hold on the receptor · A labeled establishing shot | Establish the normal release rate and show which receptor keeps it in check. |
| Molecule approaches | Soft trail · Isolated hero molecule · Leader line · Brief camera pause | Follow a single ligand that can be tracked from source to pocket. |
| Contact | Short dwell · Gentle outline pulse · Local color shift · Small change in receptor shape | Start the contact cue when the molecule reaches the pocket. |
| Signal inside the cell | Traveling light along a short path · Sequential highlights · An arrow with a T-bar for inhibition | Begin the cue at the receptor, then carry it toward the release machinery. |
| Effect at the release site | Change in emission frequency · Small pore highlight · Short status label | Put the effect at the structure responsible for it. Link its visual timing to the event that changes release. |
| Receptor blockade | Drug occupies the pocket · Inhibition cue fades · A later transmitter approaches and drifts away | Show the order as occupancy, weaker inhibitory signal, then more release. Keep either the inhibitor or the next moving ligand in focus. |
| Evidence and uncertainty | Caption qualifier · Source note · Final evidence card | Use wording such as “ممكن” or “آلية مقترحة” when the explanation shows a proposed pathway. Keep observed effects and clinical interpretation distinct. |

**Worked example.** In the reviewed mirtazapine cut (`mirtazapine-alpha2-mechanism-ar.mp4`), norepinephrine reaches the receptor around 12.4 s and the inhibitory cue reaches the release site around 13.5 s. Mirtazapine enters around 23.6 s, docks around 25.1 s, and the denser stream begins around 26.1 s. The serotonin sequence starts at 34.0 s in a separate terminal. These times describe the edit.

## Art direction

### Choose the anatomy and framing

| Element | Options to choose | Suggested starting point |
| --- | --- | --- |
| Membrane profile | Gently curved side-on · Strong curved cross-section · Slightly oblique cutaway · Thin schematic lines | For synapses, start side-on with visible thickness in both bilayers, clear space between them, and enough room for receptor shapes to protrude. |
| Membrane detail | Heads and tails · Layered rows of spheres · Smooth shaded edge · Line and fill | Use overlapping heads and visible tails for the matte style. Give the front edge a soft shadow. |
| Receptor structure | Two tall lobes · Clustered asymmetric lobes · Recessed pocket · Simple outline | Assign a recognizable silhouette to each receptor class. Keep the same receptor type visually consistent across scenes. Mark the intended interaction face. |
| Cell-side orientation | Postsynaptic above · Postsynaptic below · Left-to-right diagram | Pick the orientation that fits the story. Place the receptor on the correct membrane and keep direction consistent across connected shots. |
| Release site | Small rimmed pore · Vesicle fusion close-up · Simplified bright exit point | Use one distinct source per transmitter. Add a vesicle only when packaging or fusion is part of the explanation. |
| Ligand depiction | Rounded heavy-atom scaffold · Sculpted abstract glyph · Labeled particle | Use recognizable heavy-atom scaffolds when several agents are visible together. Use the same rendered silhouette for the moving molecule and its key. |
| Background | Blurred neuron silhouettes · Blue-violet haze · Subtle dotted grid · Plain navy | Use blurred silhouettes for organic depth and keep their contrast low behind labels. |
| Camera | Locked cutaway · Slow push-in · Small sideways drift · Cut to a second labeled view | Use a locked view for the binding and signal sequence. Add a slow drift for establishing shots or a deliberate cut when changing synapses. |
| Framing | Full-bleed illustration · Illustration inside a card · Magnified inset | Start full-bleed for curved membranes. Use an inset when the viewer needs both the binding site and anatomical context at once. |

### Choose the material and light

| Element | Options to choose | Suggested starting point |
| --- | --- | --- |
| Receptor material | Matte and lobed · Glossy sculpted · Beaded molecular · Graphic outline | Use matte, uneven lobes and a readable pocket for the current series. |
| Key light | Soft upper-left · Cool rim light · Gentle backlight · Flat illustration light | Use a soft upper-left key and a small cooler fill. Reserve brighter highlights for the active ligand or receptor. |
| Depth cues | Overlap · Contact shadow · Subtle edge blur · Haze behind structures | Combine two depth cues and keep the binding pocket sharp at the moment of contact. |
| Binding response | Short halo · Expanding ring · Gentle widening · Temporary tint | Start with one subtle response. Add a second cue only to distinguish occupancy from the downstream effect. |
| Particle finish | Soft rounded atoms · Opaque colored glyph · Translucent bead | Keep the important molecule legible at its smallest usual size. Give abstract background particles softer edges. |

### Choose a palette and legend

| Item | Suggested color for this series | Shape or cue to pair with color |
| --- | --- | --- |
| Background | Navy `#121E2B` | Soft falloff behind the scene and a clear caption area |
| Membranes | Cool blue-gray, such as `#6781A0` | Visible heads, tails, and cell-side labels |
| Presynaptic α₂ receptor | Warm ochre `#DAB16A` | Tall lobes, recessed pocket, and α₂ label |
| Postsynaptic norepinephrine receptors | Muted blue, such as `#94B5CD` | Two elongated lobes |
| Postsynaptic serotonin receptors | Lavender, such as `#B68BCB` | Broader, clustered lobes |
| Norepinephrine | Mint `#A6DBB4` | Single ring with a branched side chain |
| Serotonin | Dusty pink `#E1A0BA` | Two fused rings with a tail |
| Mirtazapine | Peach `#F2A580` | Compact four-ring scaffold |
| Inhibitory signal | Amber `#F1C785` | Traveling trace with a T-bar at the release site |
| Primary text | Near-white `#EEF3F4` | Strong text contrast with the local background |
| Labels and leader lines | Muted blue `#9EC5D8` or the labeled object’s accent | Thin line that ends at the relevant structure |

Choose **miniature molecule + name** for the legend, **inline callouts** for anatomy, or **both** when two or more agents share the frame. Include only the legend items represented in the current scene. Test a still in grayscale to see whether the shapes remain recognizable.

## Movement and timing

### Choose the molecule routes

| Route | Pick it when… | Motion to specify |
| --- | --- | --- |
| Dock at a receptor | Binding is part of the explanation | Start at a meaningful source, ease into the matching pocket, and briefly hold on contact. |
| Move along a membrane | The viewer needs to follow movement near a surface | Curve up to the surface, then glide along it at a small offset. Keep bystanders separate from binding ligands. |
| Drift out of the cleft | You want to show diffusion or illustrate how a particle leaves the view | Move sideways with gentle variation, then scale down and fade toward the edge. |
| Return to an autoreceptor | The released transmitter regulates its own terminal | Trace the molecule from the same release site back to the presynaptic receptor. |
| Arrive from a nearby terminal | A different neuron supplies the signal | Bring the ligand in from a clearly labeled side or another visible source. |
| Approach an occupied pocket | You want to show blocked access in the schematic | Stop short of the pocket and continue sideways. Keep the occupying drug visibly in place. |
| Follow a transporter | Clearance or reuptake is part of the topic | Draw a separately identified transporter and only show the relevant substrate path. |

### Choose pacing and density

| Decision | Options to choose | Suggested starting point |
| --- | --- | --- |
| Overall visual speed | Slow observation · Natural pace · Brisk action at 1.5× | Use 1.5× for this series and leave caption timing on its own timeline. |
| Focus during action | One hero molecule · One hero plus a few background molecules · Busy field | Use one hero plus background molecules. Give the hero the cleanest path and brightest relevant cue. |
| Baseline and change | Sparse scene · Moderate continuous release · Short burst | Use moderate release for baseline, fewer launches while inhibition is active, and a modestly denser stream after blockade. |
| Release transition | A new emission interval · A brief pulse followed by a denser stream · A label at the source | Schedule the change using the same event that changes the release-site cue. Render particles already in flight through the transition. |
| Trail | No trail · Short dotted arc · Soft directional glow | Use a short trail only for the molecule whose route carries the explanation. |
| Reaction dwell | Brief contact · A sustained hold · A freeze for a teaching beat | Give the contact enough screen time to see the molecule inside the pocket before the next effect begins. |
| Transitions | Straight cut · Short dissolve · Brief emphasis within one shot | Use a cut with a fresh label for a new terminal. Keep cause and effect in the same shot if the action stays in the same place. |

Treat molecule counts, timing, and size as visual choices unless the project has a quantitative dataset and an explicit scale.

## On-screen text

| Decision | Options to choose | Suggested starting point |
| --- | --- | --- |
| Language | Levantine Arabic · Formal Arabic · English · Dual-language labels | Use Levantine Arabic for the explanation. Keep short scientific identifiers such as α₂ and 5-HT near the structures they name. |
| Typeface | IBM Plex Sans Arabic · Noto Sans Arabic · Project font | Use a bold title and medium-weight captions. Check right-to-left shaping, particularly when Arabic shares a line with Latin identifiers or numbers. |
| Caption placement | Under the illustration · Low caption card · Side caption on a wider export | Set right-aligned captions below the illustration with space for two short lines. Give an extra line its own time and room. |
| Anatomy labels | Text with a leader line · Labeled pocket · Short header over a region | Place each leader endpoint on the correct feature. Reserve large labels for the few structures needed to follow the current action. |
| State labels | “إفراز أقلّ” · “كبح أقلّ” · “إفراز أكتر” · Symbol plus words | Set the label next to the affected structure and change it with the event. |
| Structure key | Miniature plus label · On-object label · Compact two-column legend | Keep the miniature’s shape and color faithful to the drawing. Pair the label with a stable icon orientation. |
| Progress cue | Thin timeline · Chapter ticks · Fade between sections · No progress cue | Use a thin muted line when the clip has multiple phases. Give captions and labels priority. |
| Source credit | Final line · End card · Companion style guide | Use a compact final line for the mechanism sources and full links in the guide. |

**720 × 1280 starting layout.** Use roughly 7–9% side margins, with the title near the upper tenth. Put the key around 70% down, captions around 77–85%, and the optional progress cue near 91%. The reviewed cut starts around 37 px for titles, 30 px for Arabic captions, and 18–21 px for anatomy labels. Scale these values with the canvas and check the smallest intended display.

## Sound and export

| Decision | Options to choose | Suggested starting point |
| --- | --- | --- |
| Sound | Silent video track · Optional effects · Narration plus captions | Use silent video for this series. Add sound only when the brief calls for it. |
| Aspect ratio | 9:16 mobile · 16:9 presentation · 1:1 square | Start in 9:16. Reframe the membranes and captions for a wider or square edit. |
| Resolution | 720 × 1280 · 1080 × 1920 | Choose 720 × 1280 for the existing mobile series. Choose 1080 × 1920 when small technical labels need more room. |
| Frame rate | 24 fps · 30 fps | Use 24 fps for the existing series or 30 fps when rapid action benefits from finer sampling. |
| Duration | 10–20 s single mechanism beat · 30–40 s concise sequence · 45–60 s full explanation | Allow time for the untreated state, binding, downstream effect, and recap. The reviewed example is 53.5 s. |
| Caption delivery | Arabic text in the video · Separate caption track · Both | Render captions in the frame for the silent series. Keep a separate editable transcript if future translation is planned. |
| Video format | H.264 MP4 · High-quality editing master when requested | Use H.264 MP4 as the shareable file. Check the duration, frame dimensions, complete decode, and the intended audio setting after export. |
| Naming | Topic + distinguishing style + language · Topic + revision date | Use a descriptive filename, such as `mirtazapine-alpha2-mechanism-ar.mp4`, and link it from the relevant style entry. |

## Pharmacology check

Checked on 23 December 2026. This covers the mechanism statements used in the videos, not prescribing.

| Statement in this guide | What the source supports |
| --- | --- |
| α₂ antagonism is one proposed contributor to the antidepressant effect | The [REMERON label](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=98ad1917-a094-44f5-a28f-a64a8cfcd887&type=display) (section 12.1) calls the mechanism unclear and says efficacy could be mediated by antagonism at central presynaptic α₂ autoreceptors and heteroreceptors, enhancing noradrenergic and serotonergic activity. |
| α₂ receptors restrain transmitter release | Shown for α₂A and α₂C in [genetically modified mice](https://pubmed.ncbi.nlm.nih.gov/10647009/). |
| Mirtazapine increases noradrenaline and serotonin signaling | Supported by a [rat electrophysiology paper](https://pubmed.ncbi.nlm.nih.gov/8930005/) (PubMed lists an erratum) and, for α₂ antagonism, the preclinical data in label section 12.2. |
| Molecule outlines: one ring (norepinephrine), two fused rings (serotonin), four rings (mirtazapine) | Consistent with the linked structure records and the label's tetracyclic description. |

The videos show only the α₂ part. The label also lists 5-HT₂, 5-HT₃, histamine H₁, peripheral α₁ and muscarinic antagonism, so a general explanation of mirtazapine should not present α₂ blockade as its only action. Animation speed, molecule counts and receptor shapes are illustrative.

## Fill-in brief

Fill only the choices you want to direct. Use the suggested starting points for the rest.

| Choice | Your pick |
| --- | --- |
| Topic and one-sentence takeaway |  |
| Visual direction or reference clip |  |
| Baseline opening and first drug appearance |  |
| View, membrane shape, and receptor types |  |
| Molecule shapes, colors, and legend |  |
| Important molecule routes and binding cue |  |
| Signal, outcome, and cue linking them |  |
| Background, light, and camera movement |  |
| Caption language, pacing, and sound |  |
| Length, aspect ratio, and export |  |
| Scientific sources and wording that needs review |  |

### Pre-export checks

- Watch the opening on its own. Check that the initial anatomy, molecule state, and legend match the baseline.
- Scrub across binding, signaling, and outcome in order. Verify that every highlighted change occurs at the relevant structure and follows the event that explains it.
- Track one molecule from its source to its destination. Check that it stays out of overlapping labels and ends in the intended pocket, surface route, or side drift.
- Check every receptor switch, the three molecule silhouettes, and the legend in a narrow mobile preview.
- Read the captions at playback speed. Check Arabic shaping and the alignment of mixed Arabic and Latin labels.
- Confirm the final file plays through, uses the intended audio setting, and is linked from the style library.

## Previous videos

These entries preserve the design and motion choices seen in the original clips. Use them as examples when picking options above.

### 1. Minimal synapse diagram

**Example** · `mirtazapine-alpha2-ar.mp4`, the first version from the chat. The file was absent from the media folder when this guide was written.

- Use a dark blue background, a thin-lined synapse diagram inside a rounded panel, and a separate caption panel. Add faint grid dots behind the diagram.
- Show a simplified terminal with circular vesicles and an outlined α₂ receptor. Use bright particles small enough to preserve a clear outline. Animate the return path as a thin dotted arc and draw the inhibition signal with a T-bar.
- Color norepinephrine turquoise, serotonin lavender, and mirtazapine gold. Represent the drug as a compact hexagonal marker. Put the mechanism comparison in two stacked rows.

### 2. Soft 3D synapse diagram

**Example** · `mirtazapine-alpha2-3d-ar.mp4`

- Use a dark indigo portrait layout with separate diagram and caption panels. Give the presynaptic terminal a round, softly lit shape. Show vesicles as shaded glassy spheres and receptors as raised, rounded forms.
- Use blue and turquoise in the norepinephrine scenes, violet and pink in the serotonin scenes, and a beveled gold marker for the drug. Keep colors saturated against the dark background.
- Bring a vesicle toward the release site while shaded transmitter particles move through the gap. Show feedback with a dotted route and brief flashes at binding or release.

### 3. Cinematic molecular close-up

**Example** · `mirtazapine-alpha2-molecular-ar.mp4`

- Fill the frame with two curved lipid bilayers. Use purple for the presynaptic membrane below and blue for the postsynaptic membrane above. Leave a readable gap between them and anchor the turquoise α₂ receptor in the presynaptic membrane.
- Build membranes and proteins from small, shaded beads. Add a slight perspective drift, edge blur, a distant blue-violet haze, and a soft glow around the key molecules.
- Use mint clusters for norepinephrine, pink clusters for serotonin, and gold clusters for mirtazapine. Use short dotted trails and small dark callout labels. This cut focuses on the presynaptic receptor and feedback.

### 4. Cinematic synapse with explicit molecule paths

**Example** · `mirtazapine-alpha2-synapse-ar.mp4`

- Use the same curved, beaded bilayers and cinematic lighting. Add two lavender-blue receptors that protrude from the upper membrane into the cleft. Label them separately from the turquoise α₂ receptor below.
- Animate three outgoing paths from the release site. A molecule can arrive at a receptor pocket and dwell briefly, glide near the membrane surface, or drift sideways and gradually shrink out of view. Leave enough distance between paths to read each motion.
- Use a short receptor glow on contact. Stage autoreceptor feedback and drug occupancy as their own movements. Keep the molecule colors and subtle camera drift from style 3.

### 5. Matte side-on receptors

**Reference** · `IMG_4546.mp4`\
**Example** · `mirtazapine-alpha2-matte-ar.mp4`

- Frame the membranes nearly straight from the side. Use a dark navy background with soft, out-of-focus neuron silhouettes and sparse floating specks. Give the bilayers cool gray-blue heads with visible tails. Use broad, gently shaded receptor lobes with a clear binding pocket.
- The reference shows this side-on receptor row at 0–2 seconds, slow ligand rotation and docking at 1–5 seconds, and a brighter receptor highlight at about 7 seconds. Reuse the framing, material, and pacing with the new topic’s own anatomy and labels.
- In the mirtazapine version, keep the two membranes separated. Use blue-gray postsynaptic receptors, ochre α₂, mint norepinephrine, dusty pink serotonin, and peach mirtazapine.
- Let larger crescent-shaped molecules turn as they move. Show a soft ring during a short binding hold and let the other molecules glide near the membrane or drift to the side and shrink. Keep the camera steady, with thin label lines and white captions below the illustration.
- Keep the drug and binding story specific to each video. The reference illustrates quetiapine. The new clip retains the mirtazapine explanation and uses a separate silent export.

### 6. Curved membranes with responsive receptors

**Reference** · `IMG_4546.mp4`\
**Example** · `mirtazapine-alpha2-relief-ar.mp4`

- Use a side-on view with both bilayers curving across the frame. Show overlapping rows of lipid heads and a soft shadow under the front edge to give each membrane thickness.
- Build the receptors from broad, overlapping lobes. Vary their size along the receptor so the ridges and pockets catch soft light at different angles. Use muted blue and two elongated lobes for postsynaptic norepinephrine receptors. When the scene switches to serotonin, use lavender and a broader body with clustered lobes. Keep the warm ochre shape for presynaptic α₂ in both scenes. These are schematic shapes.
- Keep several rotating molecules in the cleft. Let arrivals bunch slightly when release increases, with enough spacing to read the three routes. Show binding with a brief widening of the receptor lobes, a local color shift, and a soft expanding ring.
- Use the navy background and blurred neuron silhouettes from style 5. Keep the shot steady so membrane curvature, ligand movement, and receptor response stay readable. The ring and movement illustrate binding schematically.
- Pair every legend label with a miniature of the rendered molecule. Use a mint crescent for norepinephrine, a dusty pink S-shaped form for serotonin, and a peach U-shaped form for mirtazapine. The icons carry the same shape, color, and shading as the moving molecules.

### 7. Recognizable molecular scaffolds and faster motion

**Example** · `mirtazapine-alpha2-molecule-structures-ar.mp4`

- Use the curved membranes and responsive receptors from style 6. Give each substance its own silhouette using rounded atoms and bonds. Match the shape and color in the animation and the legend.
- Draw norepinephrine in mint as a single aromatic ring with a branched side chain. Draw serotonin in dusty pink as fused six- and five-membered rings with a tail. Draw mirtazapine in peach as a compact four-ring scaffold. The renderings show simplified heavy-atom connectivity, with bond orders, charges, and stereochemistry omitted. [Norepinephrine structure](https://exposome-explorer.iarc.fr/compounds/2076) · [Serotonin structure](https://www.ebi.ac.uk/chebi/CHEBI:28790) · [Mirtazapine structure](https://pubchem.ncbi.nlm.nih.gov/compound/4205)
- Run the action at 1.5×, including molecular release and drift, rotation, binding, receptor response, and feedback pulses. Keep the 53.5-second caption timeline so the reading pace remains comfortable.
- Use a modest step up in molecule density after α₂ blockade. Let the increased release become visible after mirtazapine reaches the receptor, especially when comparing the active feedback and reduced feedback scenes. Refined release animation (`mirtazapine-alpha2-release-ar.mp4`)

### 8. Mechanism in causal order

**Example** · `mirtazapine-alpha2-mechanism-ar.mp4`

- Open on normal signaling with the presynaptic receptor unoccupied by the drug. Follow one released norepinephrine molecule back to α₂. Begin the intracellular feedback pulse on contact and reduce the release rate only when the pulse reaches the release site.
- Introduce the peach mirtazapine molecule after the normal feedback sequence. Dock it, fade the inhibitory signal, then cue a brighter release site and a modestly denser stream. Show another norepinephrine molecule passing by the occupied receptor. Link the rate change and the visual cue to the same event time.
- Use pink serotonin and lavender receptors to distinguish the second synapse. Show the mint norepinephrine arriving from the side to activate presynaptic α₂. On blockade, fade its inhibitory signal before increasing the pink stream.
- Describe α₂ antagonism as one proposed contributor to the antidepressant effect. Distinguish reduced presynaptic inhibition from slowed reuptake in the recap. The pulse and molecule counts represent the sequence schematically. [REMERON label, section 12](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=98ad1917-a094-44f5-a28f-a64a8cfcd887#section-12) · [Mouse study on α₂ autoregulation](https://pubmed.ncbi.nlm.nih.gov/10647009/) · [Preclinical study on mirtazapine and serotonergic signaling](https://pubmed.ncbi.nlm.nih.gov/8930005/)
