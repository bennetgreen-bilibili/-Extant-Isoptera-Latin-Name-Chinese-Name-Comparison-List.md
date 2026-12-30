---
layout: default
title: Termite Nest Architecture and Defense Mechanisms
description: "Overview of the three termite nesting life types, stigmergic self-organized construction, the full spectrum of nest architectures and polycalic networks, lung-like mound ventilation and microclimatic homeostasis, as well as soldier mechanical defense, frontal gland chemical warfare, suicidal autothysis, and colony alarm coordination."
lang: en
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termites, nest architecture, termite mounds, ventilation, soldiers, chemical defense, mechanical defense, self-organization]
permalink: /en/basics/nests-defense/
---

# Termite Basics: Nest Architecture and Defense Mechanisms

<p class="muted">← Back to <a href="{{ site.base_url }}/en/basics/">Basics Index</a>.</p>

> Through decentralized collective coordination, termites (Blattodea: Isoptera) construct nests ranging from simple internal wood galleries to multi-meter epigeal mounds, and have evolved multi-layered defense systems spanning physical barriers, alarm communication, mechanical strikes, chemical sprays, and suicidal body-wall rupture. The physical enclosure and microclimatic regulation of the nest are tightly coupled with defensive division of labor among soldiers and workers, sustaining eusocial colonies numbering from thousands to millions of individuals.

<ul class="basics-toc">
  <li><a href="#sec-1">1. The Three Nesting Life Types</a></li>
  <li><a href="#sec-2">2. Self-Organized Construction Mechanisms and Building Materials</a></li>
  <li><a href="#sec-3">3. Full Spectrum of Nest Types, Internal Functional Zonation, and Polycalic Networks</a></li>
  <li><a href="#sec-4">4. Mound Microclimate, Ventilation Mechanisms, and Dynamic Repair</a></li>
  <li><a href="#sec-5">5. Soldier Polymorphism and Mechanical Defense</a></li>
  <li><a href="#sec-6">6. Chemical Defense, Gland Evolution, and Suicidal Autothysis</a></li>
  <li><a href="#sec-7">7. Colony Defense Coordination, Alarm Communication, and Investment Trade-Offs</a></li>
  <li><a href="#sec-8">8. References</a></li>
</ul>

## 1. The Three Nesting Life Types {#sec-1}

Based on the spatial relationship between nesting site and foraging substrate, Japanese ecologist Takuya Abe (1987) classified termites into three nesting life types: **one-piece**, **intermediate**, and **separate-piece**. This framework captures the major evolutionary gradient of termite nesting ecology and correlates closely with colony size, worker caste differentiation, and vulnerability to social parasites<sup>[13,14]</sup>.

| Life Type | English Term | Nest–Food Relationship | Extranidal Foraging | Colony Size & Longevity | Labor Caste Characteristics | Representative Taxa |
| --- | --- | --- | --- | --- | --- | --- |
| One-piece | One-piece | Nest and food are identical; the colony lives and feeds its entire life inside a single piece of wood | None | Small (hundreds to a few thousand); ends when the wood item is exhausted | No true permanent workers; labor is performed by developmentally plastic pseudergates | Most Kalotermitidae, Archotermopsidae, Hodotermopsidae, Stolotermitidae |
| Intermediate | Intermediate | Nests in one piece of wood but extends galleries or mud tubes to feed on nearby wood items | Local, short-range foraging | Moderate; can persist across multiple wood items | Often has early-diverging or semi-fixed worker lineages; some taxa retain developmental plasticity | Some Heterotermitidae (certain *Reticulitermes* spp.), Psammotermitidae (e.g., *Prorhinotermes*) (both traditionally placed in Rhinotermitidae) |
| Separate-piece | Separate-piece | Builds a fixed, highly structured central nest (subterranean, epigeal mound, or arboreal) spatially separate from food sources | Long-range systematic foraging | Large (tens of thousands to millions); colony lifespan can reach a decade to several decades | Possesses permanent, sterile true workers diverging early from the alate reproductive line | Mastotermitidae, Hodotermitidae, most Heterotermitidae (e.g., *Coptotermes*), parts of Rhinotermitidae *s.s.*, and virtually all Termitidae |

Evolutionarily, the one-piece type represents the ancestral niche closest to wood-feeding cockroaches (*Cryptocercus*). Transitions to intermediate and separate-piece life types drove the emergence of enclosed foraging galleries, large fixed nests, and irreversible true worker castes<sup>[14]</sup>. Abe's (1987) framework describes a continuous gradient with notable boundary exceptions: the most basal extant genus *Mastotermes* already practices separate-piece foraging; *Prorhinotermes* (Psammotermitidae) sits in transition between one-piece and intermediate; while Kalotermitidae are predominantly one-piece nesters spanning drywood, dampwood, and dead tree trunks, most *Neotermes* and *Glyptotermes* inhabit deadwood, dampwood, or dead portions of living trees, with only some species invading living tree tissue and a few (such as *Paraneotermes*) tunneling through desert soil to locate buried wood and roots. Expanding outward to forage also sharply elevated social parasitism risk: comparative analyses show that ~99.6% of known termitophilous rove beetles associate with foraging separate-piece or intermediate termites, versus only 0.4% with enclosed one-piece termites<sup>[13]</sup>.

## 2. Self-Organized Construction Mechanisms and Building Materials {#sec-2}

### 1. Stigmergy and Multimodal Environmental Feedback

Macroscopic termite nests often exceed an individual worker's body length by hundreds of times, yet no "foreman" holds a global blueprint. Observing nest repair in African *Macrotermes* and *Cubitermes*, French zoologist Pierre-Paul Grassé (1959) proposed **stigmergy**: workers do not coordinate construction through direct communication, but instead respond to local physical modifications left by predecessors (such as deposited soil pellets or emerging pillars), producing complex three-dimensional architecture via a self-organizing feedback loop of individual action → environmental change → subsequent worker response<sup>[6]</sup>.

Modern experiments and physical modeling show that termite self-organized construction is driven by coupled multimodal physical and chemical cues:

- **Surface curvature and geometric templates**: Quantitatively tracking early mound construction in *Macrotermes* through 3D experiments, Calovi et al. (2019) found that soil deposition correlates robustly with local **surface curvature** rather than slope or absolute height; such topographic geometry provides a far more durable "physical memory" than volatile pheromones, sufficient to trigger spontaneous pillar and wall nucleation<sup>[3]</sup>. Facchini et al. (2020) further applied a local mean-curvature phase-field growth model alongside micro-CT scans of arboreal *Nasutitermes* carton nests, reproducing the characteristic length scales and saddle-surface topology of regular layered nest chambers<sup>[5]</sup>.

- **Local humidity, evaporation flux, and airflow gradients**: Workers are acutely sensitive to ambient humidity and evaporation rates. Breaches or protrusions on nest walls experience higher local water evaporation flux due to wind and surface-area effects, attracting workers to deposit moist soil pellets until openings seal and humidity gradients vanish; micro-airflows and CO₂ gradients meanwhile guide the orientation and dynamic diameter adjustment of ventilation conduits<sup>[11,22]</sup>.

- **Chemical templates and royal cell placement**: Volatile pheromones emitted by the queen's abdomen create a stable concentration gradient acting as a natural architectural template, prompting workers to build the thick-walled royal cell at a fixed radius that avoids contacting her physogastric abdomen while expanding synchronously as she grows<sup>[14]</sup>.

### 2. Physicochemical and Biological Functions of Building Materials

Rather than passively piling raw soil, termites sort particles and blend them with biological binders to impart high mechanical strength, hygrothermal buffering, and antimicrobial protection<sup>[11,14]</sup>:

- **Particle sorting and clay enrichment**: Many mound-building termites (e.g., *Macrotermes*, *Odontotermes*) harvest fine-grained subsoil rich in clay and silt from deep underground while rejecting coarse sand, yielding mound walls with markedly higher clay content than surrounding topsoil<sup>[11,14]</sup>. Combined with salivary mucins and polysaccharide binders, dried pellets form dense microporous matrices with high compressive strength and strong capillary moisture-buffering capacity.

- **Faecal mortar**: Most non-fungus-growing termites (e.g., Heterotermitidae, Nasutitermitinae, *Cubitermes*) use semi-fluid hindgut feces as their primary cement and wall lining. Rich in partially digested lignin residues and minerals, faecal mortar dries into a hydrophobic or semi-permeable film that stabilizes subterranean tunnels against collapse and—through endogenous antimicrobials and symbiotic actinomycete metabolites—suppresses colonization by soil-borne entomopathogenic fungi<sup>[4,14]</sup>.

- **Carton**: The core structural material of arboreal nests and certain subterranean nests, compounded from chewed plant fibers, lignin-rich feces, saliva, and minor mineral soil<sup>[14]</sup>. Carton has low density and low thermal conductivity, making it lightweight, insulating, and water-resistant: its dense, hard outer shell sheds torrential rain, while its airy honeycomb interior minimizes branch load<sup>[14]</sup>.

## 3. Full Spectrum of Nest Types, Internal Functional Zonation, and Polycalic Networks {#sec-3}

### 1. Four Major Nest Categories and Subtypes

Termite nest siting, architecture, and materials vary extensively across taxa, diets, and habitats (Noirot & Darlington, 2000; Korb, 2011)<sup>[11,14]</sup>:

| Major Nest Category | Subtype | Structural & Material Features | Representative Taxa |
| --- | --- | --- | --- |
| **Wood galleries** | Drywood / dampwood / living-wood galleries | Excavated directly inside wood as flat chambers and narrow galleries without an external shell; drywood termites pack hexagonal fecal pellets into disused chambers or expel them through kick-out holes sealed with saliva and feces<sup>[14]</sup> | *Cryptotermes*, *Incisitermes* (drywood); *Zootermopsis* (dampwood); *Neotermes* and *Glyptotermes* (mostly deadwood/dampwood or dead parts of living trunks, with some species nesting in living tree tissue) |
| **Subterranean nests** | Diffuse subterranean nests | Lack a single centralized nest body; consist of crisscrossing underground tunnels and dispersed feeding/nursery chambers, extending enclosed mud sheeting and shelter tubes during foraging<sup>[14]</sup> | *Reticulitermes*, *Heterotermes* |
|  | Concentrated subterranean nests | Clearly bounded spherical, ovoid, or spongy main nest underground (carton core, fungus-comb chambers, or elaborate earthen chambers), sometimes with a surrounding paraecie cavity and satellite nests | *Coptotermes* (carton main nest in some species), *Hodotermes* (deep spherical grass-storage nests), *Apicotermes* (helical-ramp subterranean nests) |
| **Arboreal & inquiline nests** | Arboreal carton nests | Spherical, ellipsoid, or bulbous carton nests attached to trunk forks or branches; dense waterproof exterior and honeycomb interior linked to soil and canopy via bark carton runways<sup>[14]</sup> | *Nasutitermes*, *Microcerotermes*, *Constrictotermes* |
|  | Living tree-heart nests | Built inside hollowed trunks of living trees, packed with carton chambers and connected underground via roots | Certain tropical and Australian *Coptotermes* spp. |
|  | Inquiline & secondary occupation nests | Inhabit the outer walls or abandoned chambers of large mounds built by other termites (e.g., *Cornitermes*, *Macrotermes*) | *Inquilinitermes*, *Termes*, some *Microcerotermes* and Apicotermitinae |
| **Epigeal mounds** | Open-chimney mounds | Bear wide chimneys opening directly to the outside on top or sides, utilizing thermal buoyancy and wind-velocity gradients (Venturi effect) under strong winds to aid gas exchange<sup>[11,14]</sup> | *Macrotermes subhyalinus*, some *Odontotermes* spp. |
|  | Closed cathedral / spire mounds | Fully enclosed yet microporous outer wall, 2–5 m tall (extremes up to 5–9 m), with wide peripheral air ducts and a central chimney driving diurnal convective "lung" ventilation<sup>[10,11,15]</sup> | *Macrotermes bellicosus*, *M. michaelseni*, *M. natalensis*, *Odontotermes obesus* |
|  | Non-fungus clay-shell / carton composite mounds | Epigeal mounds with a hard clay outer shell and dense internal carton chambers; height varies by species, reaching extremes of 5–7 m in Australian *Nasutitermes triodiae* versus ~1–2 m typically in Neotropical *Cornitermes cumulans* | *Nasutitermes triodiae*, *Cornitermes cumulans* |
|  | Mushroom- and pagoda-shaped mounds | Built from organically enriched digested soil by rainforest and wet-savanna soil feeders; tens of centimeters tall with single or multi-tiered umbrella eaves shedding heavy rain<sup>[14]</sup> | *Cubitermes* (mushroom), *Thoracotermes*, *Procubitermes* |
|  | Compass (magnetic) mounds | Flat, thin wedge-shaped mounds up to 3–4 m tall with north–south long axes, combining dry-season solar thermoregulation and wet-season flood refuge<sup>[9]</sup> | *Amitermes meridionalis*, *A. laurensis* |
|  | Arid-zone harvester mounds | Hard, low dome- or cone-shaped earthen mounds packed with dry grass-seed and litter granaries | Australian *Tumulitermes*, *Drepanotermes* |

### 2. Internal Functional Zonation and Classic Micro-Architecture

Mature separate-piece nests are not homogeneous cavities. Following Noirot's classic topological framework, complex nests are organized concentrically into three functional zones<sup>[14]</sup>:

- **Endoecie**: The innermost habitation and reproductive core containing the **royal cell**, **nursery**, and—in fungus growers—**fungus comb chambers**. The royal cell is encased in exceedingly thick, hardened clay or high-density carton pierced only by narrow passages permitting workers and soldiers to enter while excluding predators and physically confining the physogastric queen; the nursery consists of dense thin-walled chambers in the thermally stable core; arid-zone harvesters (*Hodotermes*, *Drepanotermes*) arrange dry **granaries** of grass seeds and plant fragments around the core<sup>[14]</sup>.

- **Paraecie**: A continuous air gap separating the outer wall of the endoecie from surrounding soil or outer nest casing in many concentrated subterranean nests and mounds. It provides thermal insulation, drainage against waterlogging, and a physical moat deterring subterranean predators from tunneling directly into the core<sup>[14]</sup>.

- **Exoecie**: Peripheral structures outside the main nest shell, including ventilation chimneys, radiating subterranean foraging tunnels, surface mud sheeting, and temporary **flight slits** and launch platforms built by workers prior to alate swarming.

Several lineages have also evolved remarkable specialized micro-architectures:

- **Subterranean helical nests of *Apicotermes***: Although buried deep underground, African soil-feeding *Apicotermes* construct ovoid or spindle-shaped multi-story nests with evenly spaced horizontal floors linked by regular **helical ramps**, surrounded by outer walls perforated by highly regular rings of **wall pores** or projecting ventilation slits enabling efficient gas diffusion in deep soil<sup>[14]</sup>.

- **Rainforest trunk rain-shedding micro-architecture**: Certain rainforest arboreal termites (such as *Procubitermes*) not only build multi-tiered umbrella-capped nests on tree trunks, but also plaster rows of downward-sloping **chevron ridges** onto the bark above the nest to divert cascading stemflow to either side and prevent inundation of the nest below<sup>[14]</sup>.

### 3. Polycalism and Satellite Nest Networks

Many large separate-piece termites (e.g., *Coptotermes*, *Nasutitermes*, *Macrotermes*, *Microcerotermes*) exhibit **polycalism**: a single colony maintains one primary nest housing the primary king and queen alongside multiple satellite nests (*calies*) interconnected by subterranean tunnels or arboreal runways across a broad territory<sup>[14]</sup>. Satellite nests slash foraging transport costs to distant food patches and buffer local microclimatic swings; if the main nest is destroyed by specialized predators or struck by localized infection, colony members in satellite nests can rapidly seal off connecting galleries and even differentiate supplementary reproductives (*neotenics*) to perpetuate the colony, substantially enhancing risk dispersion and spatial expansion.

## 4. Mound Microclimate, Ventilation Mechanisms, and Dynamic Repair {#sec-4}

### 1. "Lung-Like" Mound Ventilation and Australian Compass Mounds

The combined metabolism of a giant fungus-growing termite colony and its extensive fungus combs continuously consumes O₂ while releasing copious CO₂ and metabolic heat; without efficient gas exchange, sealed subterranean chambers would rapidly suffocate. Over two decades of in situ airflow and tracer studies have revealed that a termite mound functions physiologically far more like an external **"respiratory organ" (lung)** than a simple constant-temperature air conditioner<sup>[22]</sup>.

- **Diurnally driven "lung-like" convective ventilation**: In pioneering tracer studies of closed *Macrotermes michaelseni* mounds in Namibia, Turner (2001) first showed that transient fluctuations in surface wind speed and direction penetrate porous mound walls to drive tidal, reciprocating air exchange coupled with metabolic buoyancy<sup>[22]</sup>. Turner and Soar (2008) further corrected the biomimetic architecture misconception of mounds as unidirectional thermal chimneys. In 2015, King, Ocko, and Mahadevan published in *PNAS* direct in situ airflow measurements inside *Odontotermes obesus* mounds in India<sup>[10]</sup>: during the day, thin-walled peripheral **flutes** with low thermal mass heat up rapidly, driving warm air upward along the perimeter and cooler air downward through the central **chimney** in a closed convective loop that transports deep CO₂ to the surface for diffusion; at night, the perimeter cools faster than the central chimney, reversing the circulation and completing one full lung-like respiratory cycle every 24 hours<sup>[10]</sup>. Ocko et al. (2017) extended direct airflow and CO₂ measurements to African *M. michaelseni*, confirming that solar-driven diurnal thermal convection is likewise the core ventilation engine in large African mounds, with intense savanna solar-azimuth shifts generating characteristic spatiotemporal flow asymmetries<sup>[15]</sup>. In open-chimney mounds (such as *Macrotermes subhyalinus*), higher wind speeds across the tall chimney top under windy conditions can additionally generate a **Venturi effect**, drawing exhaust air outward through negative pressure<sup>[11]</sup>.

- **Australian compass (magnetic) mounds**: On seasonally flooded plains of northern Australia, *Amitermes meridionalis* and its close relative *A. laurensis* build flat, thin wedge-shaped **compass mounds** (or magnetic mounds) up to 3–4 m tall whose long axes align consistently north–south, presenting broad flat faces to the east and west<sup>[9]</sup>. In the dry season, broad east–west faces capture low-angle morning and afternoon sunlight for rapid warming while the narrow north–south ridge minimizes midday solar heating; through solar radiation modeling, mound-rotation experiments, and heat-transfer analysis, Jacklyn (1992) showed that subtle geographic shifts in mean mound orientation match local prevailing winds and shading to maintain a stable temperature plateau on the eastern wall throughout dry-season days<sup>[9]</sup>. During wet-season flooding of the plains, the tall aboveground wedge allows the entire colony to retreat into dry upper chambers above floodwaters.

### 2. Hygrothermal Homeostasis, Extreme Habitat Adaptation, and Dynamic Nest Repair

- **High humidity maintenance and deep desert water-mining**: Because termite cuticles are exceedingly thin, many subterranean and mound-building taxa must maintain high internal relative humidity (often >95%) to prevent desiccation<sup>[14]</sup>. Beyond sealed walls and metabolic water, desert and semi-arid savanna lineages (such as *Psammotermes*, *Anacanthotermes*, and some *Macrotermes*) have evolved extraordinary deep-excavation abilities, digging vertical shafts tens of meters deep—sometimes all the way to the water table—to transport moist deep soil and water back to the nest for both hydration and evaporative cooling<sup>[11,14]</sup>.

- **Temperate seasonal vertical migration**: Many temperate subterranean termites (such as certain *Reticulitermes* species) lack tall insulating mounds; when surface soils freeze in winter, colonies migrate vertically down subterranean galleries into unfrozen deeper strata, returning to shallow soil and surface wood as soil temperatures rise in spring.

- **Rapid breach repair and dynamic remodeling equilibrium**: Whenever a mound wall or mud tube is breached, sudden airflow, light, and humidity shifts immediately summon soldiers to form a defensive cordon at the gap while crowds of workers carry moist soil pellets mixed with saliva to seal the opening within minutes to hours. Over longer timescales, large epigeal mounds are not static monuments but dynamic equilibria between rainfall erosion and continuous worker repair, continually reshaping outer contours and internal ducts as the colony grows and seasons shift<sup>[11,22]</sup>.

## 5. Soldier Polymorphism and Mechanical Defense {#sec-5}

Ants are the foremost predators of termites. Under relentless attack from ants and other arthropods, termites evolved a sterile **soldier caste** dedicated exclusively to defense. Because their heads and mandibles are heavily specialized into weapons, the vast majority of soldiers have lost the ability to feed themselves and rely lifelong on trophallaxis from workers.

### 1. Soldier Polymorphism

Depending on ecological niche and defensive complexity, soldier morphology falls into three categories:

- **Monomorphic soldiers**: The vast majority of termites (e.g., Kalotermitidae, *Reticulitermes*, *Coptotermes*, most soil feeders) possess a single soldier morph.

- **Dimorphic soldiers**: Common in *Macrotermes*, *Odontotermes*, *Schedorhinotermes*, *Rhinotermes*, and parts of Nasutitermitinae. Major and minor soldiers diverge markedly in size, anatomy, and tactical roles: in *Macrotermes*, abundant, agile minor soldiers accompany workers along foraging trails and frontlines, whereas heavily armored, massive-jawed major soldiers guard the nest core and main arteries while also patrolling foraging perimeters in many species; in *Rhinotermes*, major soldiers wield stout biting mandibles while minor soldiers have drastically reduced mandibles and a bifurcated brush-like labrum specialized for daubing frontal-gland venom<sup>[21]</sup>.

- **Trimorphic soldiers**: A few African fungus-growing termites (such as *Acanthotermes acanthothorax*) differentiate major, medium, and minor soldier morphs corresponding to finely tiered defense of the nest core, trunk galleries, and peripheral foraging lines.

### 2. Full Morphological and Biomechanical Spectrum of Mechanical Defense

Following Prestwich's (1984) classic framework and the extended eigenshape re-evaluation of head capsules and mandibles by Scholtz, MacLeod, and Eggleton (2008), mechanical soldier defenses fall into three main classes: biting/piercing/crushing, snapping mandibles, and phragmosis<sup>[17,18]</sup>:

| Mechanical Defense Class | Morphological Subtype | Biomechanical & Morphological Features | Representative Taxa |
| --- | --- | --- | --- |
| **Biting & crushing** | Heavy crushing / serrated biting | Heavily sclerotized head capsule and stout mandibles bearing multiple sharp teeth; powerful adductor muscles sever appendages or crush enemy cuticle<sup>[17]</sup> | *Mastotermes*, *Zootermopsis*, Kalotermitidae, *Microcerotermes* |
|  | Sabre-like piercing / hooked | Slender, smooth sickle-like or inwardly hooked mandibles specialized for piercing and shearing ant petioles or necks (some, like *Coptotermes*, combine biting with frontal-gland glue) | *Macrotermes*, *Syntermes*, *Coptotermes*, *Drepanotermes* |
| **Snapping mandibles** | Symmetric snapping | Slender symmetric mandibles press against each other to bend and store elastic potential energy, releasing in a high-speed strike; *Termes panamaensis* reaches peak linear velocity of ~67 m/s (~241 km/h)<sup>[19]</sup> | *Termes*, *Cavitermes*, *Inquilinitermes* |
|  | Asymmetric snapping | Strongly twisted asymmetric mandibles; the left mandible locks against the right to store elastic energy before snapping violently forward-left; *Pericapritermes nitobei* achieves 89.7–132.4 m/s peak velocity within 8.68 μs with 105.8–156.2 mN impact force, killing 90–100% of generalist ants in a single strike—among the fastest strikes known in animals (exceeding trap-jaw ants *Odontomachus* at 35–64 m/s and Dracula ants *Mystrium camillae* at ~90 m/s)<sup>[12]</sup> | Mirocapritermitinae (*Pericapritermes*), Neocapritermitinae (*Neocapritermes*, *Planicapritermes*—the latter flat-headed for narrow crevices), Termitinae (*Capritermes*) |
| **Phragmosis** | Classic plug-headed soldiers | Short, stout cylindrical head capsule with an abruptly truncated, flat or slightly concave frons and exceedingly thick, rugose cuticle; shortened mandibles tuck beneath the frontal ridge, plugging wood-gallery holes tightly as a "living wooden cork"<sup>[17,18]</sup> | *Cryptotermes*, *Calcaritermes*, some *Glyptotermes* spp. |

## 6. Chemical Defense, Gland Evolution, and Suicidal Autothysis {#sec-6}

### 1. Anatomical Evolution of Defense Glands and Major Chemical Classes

Beyond purely mechanical weaponry, termites evolved diverse exocrine defense glands. The centerpiece is the cephalic **frontal gland** unique to Neoisoptera (which, under the phylogenomic revision of Hellemans et al., 2024, comprises 7 families: Heterotermitidae, Rhinotermitidae *s.s.*, Psammotermitidae, Termitogetonidae, Stylotermitidae, Serritermitidae, and Termitidae<sup>[8]</sup>), discharging defensive secretions through the median **fontanelle**. Evolutionarily, the frontal gland radiated from a small cephalic sac (e.g., *Reticulitermes*) into a massive reservoir extending posteriorly through most of the thorax and abdomen (e.g., *Coptotermes*, *Prorhinotermes*, *Globitermes*), and ultimately into a high-pressure nozzle coupled with a conical nasus (Nasutitermitinae)<sup>[21]</sup>. Meanwhile, basal Mastotermitidae (which lack a frontal gland) and certain Macrotermitinae with reduced frontal glands (e.g., some *Macrotermes*) deploy hypertrophied **salivary (labial) glands** secreting corrosive quinones or sticky proteinaceous fluids<sup>[21]</sup>.

Reviewing 126 primary studies, Šobotník, Jirošová, and Hanus (2010) grouped termite chemical warfare into three core compound families<sup>[17,21]</sup>:

- **Terpenes**: Including volatile monoterpenes (e.g., α-pinene, limonene—acting simultaneously as solvents, irritants, and alarm pheromones), sesquiterpenes, and viscous diterpene resins, especially rich in Nasutitermitinae.

- **Quinones**: Strongly cytotoxic protein-crosslinking compounds that burn enemy cuticle and rapidly darken and harden upon contact, found in Mastotermitidae, some Macrotermitinae (labial glands), and frontal-gland secretions of certain Termitidae.

- **Aliphatic toxins and mucopolysaccharides**: Frontal glands of *Prorhinotermes* (Psammotermitidae) and *Schedorhinotermes* (Rhinotermitidae *s.s.*) produce potent contact-toxic nitroalkenes or vinyl ketones; *Coptotermes* (Heterotermitidae) soldiers eject a milky latex-like mucopolysaccharide/lipid emulsion from a wide fontanelle that coagulates rapidly in air to entangle ant mouthparts and appendages<sup>[21]</sup>.

### 2. Mechanical–Chemical Synergy and Nasute Soldiers

In many Rhinotermitidae *s.s.* (such as *Rhinotermes* and *Schedorhinotermes*), soldiers combine functional biting mandibles with an elongated brush-like labrum that daubs frontal-gland venom into wounds or onto enemy cuticle<sup>[21]</sup>. In Neotropical Syntermitinae, soldiers of *Cornitermes* and *Armitermes* convergently evolved a protruding tubular frontal process alongside functional biting mandibles (**mandibulate nasutes**), biting enemies at close range while smearing frontal secretions onto them.

Long-range chemical spraying reaches its pinnacle in the true **nasute soldiers** of Nasutitermitinae. Their mandibles are vestigial and non-functional, while the frons elongates anteriorly into a slender conical **rostrum (nasus)** housing a duct from a huge frontal gland that fills most of the head capsule and compresses the brain<sup>[18,21]</sup>. When threatened, nasutes accurately squirt fine sticky threads of monoterpene solvent and diterpene resin from several body lengths away, instantly gluing ant antennae and legs while evaporating monoterpenes act as alarm pheromones recruiting nearby soldiers<sup>[17,21]</sup>. Morphometric analyses by Scholtz et al. (2008) confirmed that glue-squirting nasutes and asymmetric snappers represent the two most extreme, non-overlapping peaks of soldier head specialization across all termites<sup>[18]</sup>.

### 3. Suicidal Autothysis and Soldierless Lineages

Because sterile soldiers and workers in advanced eusocial colonies gain no direct reproductive payoff, termites have independently evolved **suicidal autothysis (dehiscence)**—self-sacrificial body-wall rupture—multiple times in extreme defense<sup>[21]</sup>:

- **Frontal gland dehiscence in *Globitermes sulphureus* soldiers**: When surrounded by ants, soldiers of this common Southeast Asian termite violently contract their abdominal muscles to rupture a weakened ventral thoracic cuticle area (anterior to the forecoxae), unleashing abundant bright-yellow, highly viscous fluid that rapidly hardens in air and glues attackers to death. Anatomical and histological work by Bordereau et al. (1997) overturned earlier assumptions that the secretion came from salivary glands, proving the giant thoraco-abdominal reservoir is a highly modified frontal gland lacking a functional external opening, releasable only via **frontal gland dehiscence**<sup>[2]</sup>.

- **The "blue backpack" of aging *Neocapritermes taracua* workers**: Šobotník et al. (2012) reported in *Science* that as workers of this South American rainforest termite age—wearing down their mandibles and losing foraging efficiency—they accumulate blue copper-containing protein crystals (the laccase-like protein BP76, nicknamed the "blue backpack") in a pair of external dorsal pouches at the thoraco-abdominal junction<sup>[20]</sup>. When attacked, aged "blue-spotted workers" rupture their body wall, instantaneously mixing pouch-stored BP76 with harmless hydroquinone precursors from internal salivary glands to catalyze toxic, corrosive, sticky **benzoquinone** droplets—illustrating age-based allocation of high-risk defense according to declining residual foraging value<sup>[20]</sup>.

- **Worker body-wall rupture in soldierless Apicotermitinae**: Multiple Apicotermitinae lineages (such as Neotropical *Ruptitermes* and several African soil-feeding taxa) have secondarily lost the soldier caste altogether, relying on workers that rupture their abdomen or thoraco-abdominal junction to release sticky gut contents or hemocoelic secretions<sup>[16]</sup>. Ultrastructural and electrophoretic studies by Poiani and Costa-Leonardo (2016) on *Ruptitermes reconditus*, *R. xanthochiton*, and *R. pitan* demonstrated that their paired dorsal rupturing structures between metathorax and abdomen are not typical exocrine glands, but specialized **dehiscent organs** derived from fat-body cells that burst to release protein-rich adhesive secretions immobilizing attackers<sup>[16]</sup>.

## 7. Colony Defense Coordination, Alarm Communication, and Investment Trade-Offs {#sec-7}

### 1. Substrate Vibratory Alarms and Chemical Alarm Pheromones

When intruders breach a nest, termites coordinate rapid colony-wide mobilization in dark, enclosed gallery networks through coupled vibratory and chemical signals:

- **Substrate vibratory alarms**: Many termites (e.g., *Zootermopsis*, *Macrotermes*, *Cryptotermes*) respond to disturbance by **head-banging (drumming)** against gallery walls or high-frequency **tremulation**, transmitting low-frequency pulsed vibrations through wood or soil. Because solid substrates conduct these pulses over long distances with low attenuation, alerts reach deep chambers swiftly, prompting nearby workers to retreat while guiding soldiers directly toward the vibration source.

- **Chemical alarm pheromones and caste-divergent responses**: Volatile monoterpenes from neoisopteran soldier frontal glands combine with **trail pheromones** from worker/soldier sternal glands to form a dual-channel alarm system<sup>[21]</sup>. At an attack site, elevated frontal-gland volatiles and trail pheromones trigger diametrically opposite caste responses: **soldiers** exhibit positive chemotaxis and heightened aggression, surging along the pheromone gradient as reinforcements, whereas **workers** display negative chemotaxis or defensive retreat—carrying eggs and larvae to safety while others haul soil pellets to wall off the breach<sup>[21]</sup>.

### 2. Architectural Geometry, Worker Counter-Tactics, and Open-Air Foraging Formations

- **Gallery geometry and walling-off (entombment)**: Entrances and trunk tunnels of subterranean and carton nests feature narrow single-file bottlenecks, multi-level labyrinthine forks, and blind decoy passages that neutralize raiding ants' numerical superiority and multiply the local combat power of a few defending soldiers<sup>[14]</sup>. When a perimeter fails or a chamber suffers severe pathogen outbreak, workers rapidly execute **walling-off (entombment)**, sealing damaged galleries with mud and feces within minutes—and when necessary, walling off embattled soldiers or infected chambers on the outside to save the core colony<sup>[14]</sup>. Workers of some soil feeders (e.g., *Cubitermes* and certain soldierless Apicotermitinae) also curl their abdomens to smear sticky or repellent feces onto invaders' mouthparts and antennae (**defecation defense**).

- **Cryptic avoidance vs. open-air foraging columns**: Most subterranean and wood-dwelling termites rely on nocturnal activity and fully enclosed mud sheeting; upon disturbance, soldiers hold the breach while workers retreat and reseal it. By contrast, a handful of open-air foraging lineages (such as Southeast Asian *Hospitalitermes* and *Longipeditermes*, and African *Hodotermes* and some *Macrotermes*) march long distances in exposed columns: unarmed workers stream densely down the center while ranks of soldiers line both flanks facing outward as a mobile "living guardrail"<sup>[14,17]</sup>.

- **Intraspecific inter-colony border defense**: Separate-piece termites regularly encounter conspecific neighbors along foraging territory boundaries. Nestmate recognition relies chiefly on **cuticular hydrocarbon (CHC)** profiles; encountering non-nestmates with mismatched CHCs triggers fierce soldier and worker skirmishes followed by rapid walling-off of connecting galleries to secure territorial exclusivity.

### 3. Soldier Proportions and Macroevolutionary Investment Trade-Offs

Because soldiers are completely sterile and mostly incapable of self-feeding, an excessive soldier ratio drains colony nutrition, whereas too few soldiers leave the colony vulnerable. Consequently, soldier proportions vary dramatically across species (most fall between 1% and 30%, occasionally higher in certain *Hospitalitermes* or Kalotermitidae, and dropping to 0% in soldierless Apicotermitinae)<sup>[7]</sup> and adjust plastically at the colony level with predation pressure, nutrition, and colony size.

From a macroevolutionary perspective, termites exhibit clear functional trade-offs among **physical nest fortification, mechanical weaponry, and chemical weaponry**:

- **One-piece wood nesters**: Relying on solid wood as a formidable physical barrier, they favor low-investment **phragmotic plug-headed soldiers** or stout biters with minimal reliance on complex chemical sprays;

- **Separate-piece extranidal foragers**: Exposed frequently to surface and canopy predation, they radiated heavily into low-per-capita-cost, long-range swarming **glue-squirting nasutes** (Nasutitermitinae) or **dimorphic/trimorphic soldiers** combining mechanical and chemical strikes;

- **Subterranean soil feeders**: Sheltered by soil and narrow tunnels, they specialized into lethal single-strike **asymmetric snappers**, or—in several Apicotermitinae—abandoned the soldier caste altogether in favor of low-maintenance worker **suicidal autothysis**, defecation defense, and walling-off<sup>[12,16,18,21]</sup>.

## 8. References {#sec-8}

<sup>[1]</sup>Abe, T. (1987). Evolution of life types in termites. In: Kawano, S., Connell, J. H., & Hidaka, T. (Eds.), *Evolution and Coadaptation in Biotic Communities* (pp. 125–148). Tokyo: University of Tokyo Press.

<sup>[2]</sup>Bordereau, C., Robert, A., Van Tuyen, V., & Peppuy, A. (1997). Suicidal defensive behaviour by frontal gland dehiscence in *Globitermes sulphureus* Haviland soldiers (Isoptera). *Insectes Sociaux*, 44(3), 289–297. https://doi.org/10.1007/s000400050049

<sup>[3]</sup>Calovi, D. S., Bardunias, P., Carey, N., Turner, J. S., Nagpal, R., & Werfel, J. (2019). Surface curvature guides early construction activity in mound-building termites. *Philosophical Transactions of the Royal Society B: Biological Sciences*, 374(1774), 20180374. https://doi.org/10.1098/rstb.2018.0374

<sup>[4]</sup>Chouvenc, T., Efstathion, C. A., Elliott, M. L., & Su, N.-Y. (2013). Extended disease resistance emerging from the faecal nest of a subterranean termite. *Proceedings of the Royal Society B: Biological Sciences*, 280(1770), 20131885. https://doi.org/10.1098/rspb.2013.1885

<sup>[5]</sup>Facchini, G., Lazarescu, A., Perna, A., & Douady, S. (2020). A growth model driven by curvature reproduces geometric features of arboreal termite nests. *Journal of The Royal Society Interface*, 17(168), 20200093. https://doi.org/10.1098/rsif.2020.0093

<sup>[6]</sup>Grassé, P.-P. (1959). La reconstruction du nid et les coordinations interindividuelles chez *Bellicositermes natalensis* et *Cubitermes* sp. La théorie de la stigmergie: Essai d'interprétation du comportement des termites constructeurs. *Insectes Sociaux*, 6(1), 41–80. https://doi.org/10.1007/bf02223791

<sup>[7]</sup>Haverty, M. I. (1977). The proportion of soldiers in termite colonies: a list and a bibliography (Isoptera). *Sociobiology*, 2(3), 199–216.

<sup>[8]</sup>Hellemans, S., Rocha, M. M., Wang, M., et al. (2024). Genomic data provide insights into the classification of extant termites. *Nature Communications*, 15, 6724. https://doi.org/10.1038/s41467-024-51028-y

<sup>[9]</sup>Jacklyn, P. M. (1992). "Magnetic" termite mound surfaces are oriented to suit wind and shade conditions. *Oecologia*, 91(3), 385–395. https://doi.org/10.1007/bf00317628

<sup>[10]</sup>King, H., Ocko, S., & Mahadevan, L. (2015). Termite mounds harness diurnal temperature oscillations for ventilation. *Proceedings of the National Academy of Sciences*, 112(37), 11589–11593. https://doi.org/10.1073/pnas.1423242112

<sup>[11]</sup>Korb, J. (2011). Termite mound architecture, from function to construction. In: Bignell, D. E., Roisin, Y., & Lo, N. (Eds.), *Biology of Termites: A Modern Synthesis* (pp. 349–373). Dordrecht: Springer. https://doi.org/10.1007/978-90-481-3977-4_13

<sup>[12]</sup>Kuan, K.-C., Chiu, C.-I., Shih, M.-C., Chi, K.-J., & Li, H.-F. (2020). Termite's twisted mandible presents fast, powerful, and precise strikes. *Scientific Reports*, 10, 9462. https://doi.org/10.1038/s41598-020-66294-1

<sup>[13]</sup>Mizumoto, N., Bourguignon, T., & Kanao, T. (2022). Termite nest evolution fostered social parasitism by termitophilous rove beetles. *Evolution*, 76(5), 1064–1072. https://doi.org/10.1111/evo.14457

<sup>[14]</sup>Noirot, C., & Darlington, J. P. E. C. (2000). Termite nests: architecture, regulation and defence. In: Abe, T., Bignell, D. E., & Higashi, M. (Eds.), *Termites: Evolution, Sociality, Symbioses, Ecology* (pp. 121–139). Dordrecht: Kluwer Academic Publishers. https://doi.org/10.1007/978-94-017-3223-9_6

<sup>[15]</sup>Ocko, S. A., King, H., Andreen, D., Bardunias, P., Turner, J. S., Soar, R., & Mahadevan, L. (2017). Solar-powered ventilation of African termite mounds. *Journal of Experimental Biology*, 220(18), 3260–3269. https://doi.org/10.1242/jeb.160895

<sup>[16]</sup>Poiani, S. B., & Costa-Leonardo, A. M. (2016). Dehiscent organs used for defensive behavior of kamikaze termites of the genus *Ruptitermes* (Termitidae, Apicotermitinae) are not glands. *Micron*, 82, 63–73. https://doi.org/10.1016/j.micron.2015.12.011

<sup>[17]</sup>Prestwich, G. D. (1984). Defense mechanisms of termites. *Annual Review of Entomology*, 29(1), 201–232. https://doi.org/10.1146/annurev.en.29.010184.001221

<sup>[18]</sup>Scholtz, O., MacLeod, N., & Eggleton, P. (2008). Termite soldier defence strategies: a reassessment of Prestwich's classification and an examination of the evolution of defence morphology using extended eigenshape analyses of head morphology. *Zoological Journal of the Linnean Society*, 153(4), 631–650. https://doi.org/10.1111/j.1096-3642.2008.00396.x

<sup>[19]</sup>Seid, M. A., Scheffrahn, R. H., & Niven, J. E. (2008). The rapid mandible strike of a termite soldier. *Current Biology*, 18(22), R1049–R1050. https://doi.org/10.1016/j.cub.2008.09.033

<sup>[20]</sup>Šobotník, J., Bourguignon, T., Hanus, R., Demianová, Z., Pytelková, J., Mareš, M., Foltynová, P., Preisler, J., Cvačka, J., Krasulová, J., & Roisin, Y. (2012). Explosive backpacks in old termite workers. *Science*, 337(6093), 436. https://doi.org/10.1126/science.1219129

<sup>[21]</sup>Šobotník, J., Jirošová, A., & Hanus, R. (2010). Chemical warfare in termites. *Journal of Insect Physiology*, 56(9), 1012–1021. https://doi.org/10.1016/j.jinsphys.2010.02.012

<sup>[22]</sup>Turner, J. S. (2001). On the mound of *Macrotermes michaelseni* as an organ of respiratory gas exchange. *Physiological and Biochemical Zoology*, 74(6), 798–822. https://doi.org/10.1086/323990

<sup>[23]</sup>Turner, J. S., & Soar, R. C. (2008). Beyond biomimicry: What termites can tell us about realizing the living building. *Proceedings of the First International Conference on Industrialized, Integrated, Intelligent Construction (I3CON)*, Loughborough University, 221–237.
