# Traits

**Marked for future review (2026-07-04):** every trait in this file — old and newly added alike — is provisional. Reaching the 25-trait target doesn't mean any individual trait is locked in; names, bonuses, penalties, and stat/skill gates are all subject to adjustment once actual design & development work reaches character creation, and adding more traits later may prompt revisiting ones already here (for balance, overlap, or thematic fit). Treat this whole file as a working draft, not final content.

Traits are major, permanent choices made during **Character Creation**. You may select **up to 4** traits. Taking more traits progressively increases overall difficulty.

**Target trait count, established 2026-07-04 (modeled on Fallout: New Vegas's 10 base + 6 Old World Blues, max 2 selectable — scaled up considerably):**
- **Base game: 25 traits** (target; **27 currently designed** as of 2026-07-04 — see consolidation note below and the Fallout-Adapted Traits section — target already cleared, with room for a few more if good ideas come up).
- **Each of the 7 DLCs adds +5 traits** to the pool (6 subnet DLCs + the South Pole DLC, Kendra Heinrich's "Echoes of Amundsen").
- **Grand total with base game + all 7 DLCs: 60 traits** (25 + 7×5).
- **Max selectable at character creation: 4** (up from FNV's 2) — a player who owns every DLC chooses from the full 60-trait pool but still only picks up to 4, same as a base-game-only player choosing from 25.

**Consolidation note (2026-07-04):** this file previously listed only 10 traits; 7 more (the "AP-Economy" group below) existed separately in `Core-Mechanics/Action_Points_Perks_and_Traits.md` and weren't being counted toward the trait total anywhere. Merged here so this file is the single authoritative trait list — 17 total, not 10.

**Redesigned in full, 2026-07-28** — all 10 originally referenced skill names that don't exist anywhere in
the real, finalized 25/26-skill list (`Skills.md`, locked 2026-07-26), a holdover from an older, pre-lock
skill taxonomy. Every trait below has been rebuilt against real skills, with more varied mechanic shapes
(conditional bonuses, access-gate discounts, resource-cost reductions, stat trades) instead of the old
uniform "+15%/+15% skill, -1 stat" pattern.

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Lattice Mind** | +20% Repair success on jury-rigged/patched-together equipment<br>Hacking targets that are themselves improvised/non-standard systems require 1 tier lower access threshold | -1 Humanity | Hidden paths, tech innovators — sees hidden order in patched-together systems, not people |
| **Cold-Blooded Optimizer** | +20% Chemistry when synthesizing siligel or industrial compounds<br>-20% material cost when repairing/crafting via efficiency-optimized methods<br>+2 Calculation | -2 Humanity | Industrial efficiency, cold optimization over warmth |
| **Empathic Bridge** | +20% Speech effectiveness specifically in de-escalation/conflict-avoidance dialogue<br>+2 Humanity | -1 Might | Social, non-lethal diplomats |
| **Ripple Intuitive** | +20% Insight when reading a volatile/escalating situation<br>+25% effect from environmental hazards triggered in combat (fire, explosives, hazardous terrain) | -1 Calculation while under high stress | Crisis exploitation — reads and exploits chaotic, cascading situations |
| **Frontier Hardened** | +20% Survival and Outdoorsman effectiveness while outside the domed/interior districts<br>+15% Repair specifically on field repairs made away from proper facilities<br>+1 Engine while outside domed/interior districts | -1 Humanity while inside civilized/interior districts | Sagittarius/frontier explorers |
| **Narrative Ghost** *(escalated 2026-07-28 after becoming the forbidden trait for 8 companions — Naizelle, Villena, Ji-Eun, Trisha, Seica, Flora, Vosora, Ayako — its real cost had grown well past the original bonus's weight, the same issue Cut Losses hit at 5. Two additions layered on, matching the name's own "leaves no trace" identity)* | +20% Deception<br>+15% Narrative<br>Unlocks an extra dialogue option to probe any NPC for rumors/information<br>+1 Nerve<br>**Once per reputation-affecting act, retroactively erase that act's reputation consequence entirely — as though it was never traced back to the player**<br>**Negative Reputation gains permanently reduced by 25% across the board, stacking with the once-per-act erasure above** | -1 Humanity ("harder to build genuine trust") | Information brokers, manipulators — someone who leaves no trace in the story others tell, both in the rare complete erasure and the everyday background protection |
| **Engine Overclocker** | +1 Engine<br>Once per combat, when at 0 AP, immediately gain a burst of +3 temporary AP | After using the burst: -2 Engine and -2 Agility until the end of combat (burnout) | High-risk players, emergency-overclock builds |
| **Humanity Anchor** | +1 Humanity<br>+20% Insight specifically when interacting with the active companion<br>Bond-building progress with the active companion accelerates (`Core-Mechanics/Fragmentation_Matrix.md`) | -10% skill gain specifically in Calculation-governed skills (Chemistry, Hacking, Cryptography, Energy Weapons) | Roleplay / companion-focused builds |
| **Undergrid Phantom** | +20% Repair<br>+15% Sneak specifically in low-light or underground environments | -1 Might | Virgo infiltrators |
| **Sonic Resonance** | +20% Narrative and Speech when performing publicly<br>Reputation gains specifically in Leo progress faster (ties to the district's own "recognition levels" system, `District_Canon_Reference.md`) | -1 Might | Leo artistic/performer builds |
| **Cut Losses** *(added 2026-07-28 — surfaced while assigning companion romance forbidden-trait gates for Favi della Torre; see `Core-Mechanics/Companion_System.md`'s "Forbidden Traits" section. **Escalated 2026-07-28** after becoming the forbidden trait for 5 companions (Favi, Villena, Michelle, Trisha, Seica) — its real cost had grown well past the original bonus's weight. First revision (50% less AP to flee, +survive-at-1-HP-once-per-combat) was itself corrected the same day: a mere AP discount on fleeing is pointless since AP fully replenishes once combat ends anyway, and 1 HP survival is barely a reprieve)* | **Zero AP cost to flee from combat** (not just discounted — fleeing costs nothing at all)<br>**When reduced to 0 HP, instead of going down, automatically disengage from combat and survive with 50% HP instead — once per combat** | The active companion's Bond-building progress (`Core-Mechanics/Fragmentation_Matrix.md`) is permanently halved | A character whose defining instinct is saving themselves first, at real cost to building trust with anyone traveling alongside them — the opposite of a protector archetype. A genuine anti-death safety net, proportional to how disqualifying this trait has become across the romance roster |
| **Greener Pastures** *(added 2026-07-28, flagged for future renaming — surfaced while considering Michelle Stanton's forbidden traits, but ultimately NOT used for her; see `Forbidden_Trait_Design_Method.md`'s design history for why. Originally conceived with a "first time trading with this merchant/district" conditional trigger, but every conditional version tested — per-district novelty (hard 13-use ceiling), per-merchant novelty (still exhaustible, just at a higher ceiling), and a 7-day recency cooldown (freely resettable via any Wait mechanic, making the "cost" illusory) — broke under scrutiny. Settled on a flat, unconditional bonus instead, the same shape Cut Losses already uses, with no exploit surface at all)* | +10% Barter effectiveness, always active, no trigger condition | Reputation with any single district can never rise above "Liked" — the top tier, Idolized, is permanently locked out everywhere | A character who is always good at finding an advantageous deal, wherever they are, but never stays anywhere long enough to be truly beloved in one place |
| **Fists First** *(added 2026-07-28 — surfaced while considering Trisha Miller's forbidden traits, but ultimately NOT used for her; her own personal philosophy is "words first, fists only when words fail," so a violence-first personality reads as distasteful to her rather than an outright dealbreaker — see `Forbidden_Trait_Design_Method.md`)* | Attacks made as the opening action of combat deal +15% damage | De-escalation/conflict-avoidance dialogue options are never available in any conversation — a real structural loss, not a skill percentage penalty | A character who skips straight to violence with no patience for talking anything through — doesn't hesitate to escalate immediately |
| **Demagogue** *(added 2026-07-28, renamed from working title "Crowd Pleaser" — surfaced while considering, and confirmed applied to, Trisha Miller's forbidden traits; see `Forbidden_Trait_Design_Method.md`. **Production dependency flagged 2026-07-28:** this trait's bonus is only meaningful if the game actually contains a sufficient number of interactions where the player addresses crowds/groups of people, not just one-on-one dialogue — not yet confirmed to exist in adequate quantity; revisit once dialogue/quest content design reaches that question)* | +20% Speech/Narrative effectiveness specifically when addressing groups or public gatherings | Every NPC's first impression of this character defaults to skeptical/wary, regardless of stats — a universal handicap overcome only individually, not a stat penalty | A performer of conviction rather than a holder of it — someone who tells crowds what plays well rather than what's true, in direct contrast to a character whose credibility depends on their public voice being genuinely real |
| **[NAME TBD — "Broad Strokes" working title]** *(flagged 2026-07-28, deliberately held/unfinished — surfaced while considering Majyao Bisyugota's forbidden traits, but set aside rather than applied to her or finalized. See `Forbidden_Trait_Design_Method.md`. **The bonus is still undecided** — three candidates floated, none chosen: (1) +15% Speech (a confident, direct communicator who doesn't hedge or dwell on nuance), (2) +15% Survival/Outdoorsman ("broad strokes" applied to navigation — reads the general lay of the land without needing every landmark), (3) a flat combat-initiative bonus (acts first when combat begins). An initial "+15% Barter on fast, decisive trades" version was rejected — the game has no timer/speed mechanic for trades to hook into, and inventing one just for this trait's flavor would be an unnecessary new system, the same lesson as Greener Pastures' own balance history)* | **TBD — pick one of the three candidates above (or propose another) before finalizing** | Never notices small environmental details, hidden objects, or subtle discrepancies, regardless of Investigation stat — a hard override, not a percentage penalty, the same shape as Demagogue's universal first-impression skepticism | A character who thinks and acts in broad strokes, decisive and big-picture, at the cost of ever noticing the small specific thing a detail-oriented person would catch |
| **One-Way Exchange** *(flagged 2026-07-28 for future review, not finalized — surfaced while considering Vosora Lashár Tanslock's forbidden traits, but NOT applied to her sheet for now. See `Forbidden_Trait_Design_Method.md`. Went through two corrections the same day: the bonus was originally a percentage success-chance improver, which doesn't exist as a mechanic in this game's flat-threshold system (`Skills.md`'s "Flat Thresholds, No Dice Rolls" law); corrected to a flat skill-point bonus instead, then corrected again after an initial version used MACHINE-stat-scale numbers (+2, meaningful on a 1-10 stat) on what should be a skill-scale bonus (1-100), where +2 is negligible. **Real remaining concern, not yet resolved:** the bonus requires tracking which specific pieces of information/clues were NPC-given versus self-discovered, and tagging specific skill checks throughout the game as "informed checks" this trait applies to — a genuine per-quest content/tagging cost, not a one-time system, similar in shape to Demagogue's crowd-content dependency)* | +20 to effective Investigation, specifically for skill checks that use information or a clue gained from another character | NPCs who share a piece of information with this character never volunteer a second one — a hard, permanent cutoff, not a percentage penalty | A character who only ever takes knowledge from others without ever reciprocating — an intellectual free-rider, distinct from Narrative Ghost's deception since this isn't about lying, just never giving anything back |
| **No Mercy** *(added 2026-07-28 — surfaced and developed while considering Ayako Hayashi's forbidden traits; see `Forbidden_Trait_Design_Method.md`. Scope note: an initial penalty version — "any interaction with a human, whenever a violent option exists, auto-fires it" — was scaled back after being flagged as the largest production dependency any trait in this pass had needed, requiring every human-NPC dialogue scene in the game to be checked. Narrowed to already-tense/hostile scenes specifically, a much smaller and more tractable content category)* | **+20% critical hit chance and +50% critical damage against robots<br>+40% critical hit chance and double critical damage against humans** — a deliberate, flavorful asymmetry: this character is mechanically far more dangerous, and far less restrained, specifically toward humans than toward robots | In already-tense/hostile scenes involving a human, whenever a violent option exists, it automatically becomes the next step — no player choice at that point, the violent branch fires on its own | A character constitutionally incapable of mercy once a human confrontation turns adversarial — someone who has no capacity to hold back, spare, or accept a human's surrender |
| **Pacifist** *(added 2026-12-02, the developer's own idea, from `ideas_for_new_traits_and_perks.md`)* | **2x XP from every non-violent source** (completing quests, passing skill checks, hacking terminals, picking locks)<br>Quest-completion XP is doubled only if the player took no life while completing that quest; otherwise it is normal (1x) | **Killing gives 0 XP**<br>**On Regular difficulty, killing has no other effect** (the 2x XP stays); **on Hardcore Mode, the first kill permanently ends the 2x XP**<br>"Taking a life" means destroying any person, robot or human alike; mindless machines (turrets, drones) don't count | A character determined to prove that violence is never the answer; balances a playthrough built on never taking a life |

### AP-Economy Traits *(merged 2026-07-04 from `Core-Mechanics/Action_Points_Perks_and_Traits.md`, where they originally lived)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **High-Output Frame** | +2 base AP per turn | -1 to all MACHINE stats when below 50% health (systems running hot) | Aggressive, high-health tank builds |
| **Efficient Design** | Movement costs 1 fewer AP per turn (minimum 1) | -1 Agility | Mobility/exploration builds |
| **Overclocked Prototype** | +3 AP on the first turn of every combat | -2 AP on all subsequent turns of that combat (systems need time to stabilize) | Alpha-strike, opening-heavy playstyles |
| **Fragile but Fast** | +2 Agility | Taking damage costs 1 AP on the next turn (stackable up to -3) | Glass-cannon Agility builds |
| **Steady Nerves** | Nerve counts as 2 higher for the AP modifier calculation | -1 Agility | NODE/tactical combat builds |
| **Minimalist Frame** | +15% movement speed when carrying less than 30% of carry weight | -2 AP per turn when encumbered | Light/stealth scout builds |
| **Echo Chamber** | Occasionally gain +2 temporary AP near Arcanet nodes or during blackouts (unpredictable) | Occasionally lose 1-2 AP at the start of your turn due to system interference | Arcanet-adjacent, unpredictable playstyles |

### Fallout-Adapted Traits *(added 2026-07-04, ported from Fallout: New Vegas's 16-trait roster after a comparison pass — see `project_fallout_trait_perk_adaptation` memory)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Built to Destroy** | +5% critical hit chance | Equipment (weapons, armor, robot components) degrades 15% faster | High-risk-reward aggressive builds |
| **Good Natured** | +5% effectiveness with all non-combat skills | -5% effectiveness with all combat skills | Diplomats, non-lethal builds |
| **Fast Shot** | Ranged weapon attacks cost 20% less AP | -20% ranged weapon accuracy | Volume-of-fire, aggressive gunplay |
| **Trigger Discipline** | +20% ranged weapon accuracy | Ranged weapon attacks cost 20% more AP | Precision, patient gunplay — direct opposite of Fast Shot |
| **Heavy Handed** | +20% melee/unarmed damage | -60% critical damage with melee/unarmed | Might-focused brawlers |
| **Kamikaze** | +10 AP | -15% armor effectiveness (damage resistance) | High-AP glass-cannon builds |
| **Hoarder** | +25 carry weight *(exact lbs/kg baseline TBD pending Inner Tepenia's own carry-weight economy numbers)* | -1 to all MACHINE stats while carrying less than the carry-weight threshold *(TBD, same dependency)* | Scavenger/salvage-culture builds (Undergrid, Rothera/Troll/Belgrano mechanic culture) |
| **Skilled** | +5% effectiveness to every skill | -10% XP gained | Generalist builds |
| **Claustrophobia** | +1 to all MACHINE stats while outdoors (Frostlands, exposed terrain) | -1 to all MACHINE stats while indoors (enclosed districts, Undergrid) | Frostlands/Sagittarius explorers |
| **Agoraphobia** *(added 2026-07-04, the user's own requested counterpart to Claustrophobia — exact opposite effect)* | +1 to all MACHINE stats while indoors | -1 to all MACHINE stats while outdoors | Undergrid/enclosed-district specialists |
| **Wild Wasteland** *(added 2026-07-28 — see its own dedicated file, `Wild_Wasteland_Trait.md`, for full design)* | **None — zero stat effect**, matching the real FNV trait exactly | **None** | Purely a content-flag: swaps in/adds special encounters and references throughout the game, and (2026-12-02) unlocks special dialogue options, mixing in-universe absurdism with real-world meta references; quantity and placement decided organically over time, not fixed upfront |
| **Hot Tempered** *(added 2026-07-28, renamed from FNV's "Hot Blooded" — robots run on synovial-fluid-equivalent lubricant rather than blood in the literal sense, so the developer renamed it to fit; verified against the real perk)* | +15% damage while below 50% health | -2 Humanity, -2 Agility, and -2 Investigation while below 50% health *(Perception → Humanity, per `MACHINE_Stats.md`'s own stated FNV-equivalent mapping — Humanity = "Perception + Charisma"; Investigation added on top per developer request, since Investigation is this system's own pattern-recognition/analysis stat — another facet of what a real loss of Perception would degrade)* | Aggressive, low-health-threshold glass-cannon builds — pairs naturally with All-In Brawler/Kamikaze |
| **Loose Cannon** *(added 2026-07-28, verified against the real perk — AP-cost translation follows the same pattern already used for Fast Shot)* | Thrown weapon attacks cost 30% less AP | Thrown weapons have 25% less range | Volume-of-throws builds (`Combat/Throwing_Weapons.md`) |
| **Small Frame** *(added 2026-07-28, verified against the real perk — currently decorative, see note below)* | +1 Agility | Fragile limbs (25% extra limb damage) *(decorative until a limb-specific damage system exists — see `Perks/FNV_Perk_Cross_Reference_Audit.md`'s "Blocked on a Missing System" table and the matching `TODO.md` entry)* | Agility-focused builds willing to trade limb durability for speed |

**Limb-specific damage system — developer-confirmed wanted, 2026-07-28.** Small Frame's own penalty depends
on it existing, and the developer explicitly confirmed (independent of this trait) that "limb-crippling
should absolutely be a functionality in Inner Tepenia, just like in Fallout." This elevates the existing
`FNV_Perk_Cross_Reference_Audit.md`/`TODO.md` blocker (previously flagged only for Adamantium Skeleton/Eye
for Eye) from a neutral "blocked" note to a confirmed future system — see those files' updated entries.

**Cross-series note on Claustrophobia/Agoraphobia, flagged 2026-07-28 — for future reference, not an Inner
Tepenia change:** both traits will be **absent from Outer Tepenia 1 and 2**. In both games the player is
either piloting a ship in space or inside orbital infrastructure interacting directly with other characters —
there's no meaningful indoor/outdoor distinction left for either trait to key off, rendering the whole
concept pointless in those two settings. **Both traits return for Outer Tepenia 3 ("New Centauri")** — that
installment is set in the Centauri star system, where inhabited, landable planets restore a genuine
outdoor/indoor distinction for the traits to apply to. See `project_outer_tepenia_series` memory for the
fuller cross-series context this fits into.

**Status check, 2026-07-28 — reconciling against the full FNV 16-trait roster the developer dropped in
`to-be-integrated/Fallout_New_Vegas_-_traits_-_full-list.txt`:** 13 of 16 now addressed (the 9 original plus
Wild Wasteland, Hot Tempered, Loose Cannon, Small Frame). **3 remain, each blocked on a prerequisite system
that doesn't exist yet, confirmed 2026-07-28:**
- **Early Bird** (day/night-dependent SPECIAL bonus/penalty) — needs a day/night cycle, which doesn't exist
  anywhere in the current docs (same blocker already flagged for the FNV perks Night Person/Solar Powered in
  `FNV_Perk_Cross_Reference_Audit.md`).
- **Four Eyes** (+Perception while wearing glasses, permanent −1 otherwise) — needs a robot equivalent of
  "wearing glasses": some kind of equippable/removable optical or sensory augmentation slot. **Genuinely new
  gap, not previously flagged anywhere.**
- **Logan's Loophole** (chems last longer, addiction set to zero, locks level cap at 30) — needs a robot
  equivalent of substance addiction, distinct from Glitch-Coolant (which is confirmed social/flavor, not a
  combat-chem or addiction mechanic) — same blocker already flagged for the FNV perks Chemist/Chem Resistant/
  Implant GRX in `FNV_Perk_Cross_Reference_Audit.md`.

### Stat-Gap Traits *(added 2026-07-24, marked for possible future renaming — see the gap note below)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Load-Bearing** | +2 Might | -1 Agility | A frame built for raw output at the cost of nimbleness — Aries/Power Core culture |
| **Cold Calculation** | +2 Calculation | -1 Humanity | Thought optimized past the point of patience for messy human/robot feeling — Capricorn/Gemini technocrat builds |
| **Bridge Feedback** | +2 Investigation while jacked in | -1 Humanity while jacked in | Other minds' patterns bleed through the Bridge Unit connection, sharpening pattern-recognition at a real emotional cost |

### Combat-Specialization Traits *(added 2026-07-26, marked for possible future renaming)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **All-In Brawler** | Power Attacks (see `Combat/Power_Attacks.md`) add +10× Might to damage, applying to both normal and critical hits | The Power Attack vulnerability window worsens from the base -20% DT/-20% DR to **-40% DT/-40% DR, lasting two turns instead of one** | The purest possible glass-cannon melee build — enormous burst damage from a single swing, at the cost of a much longer, much deeper vulnerability window afterward |
| **Disciple of the Blade** *(added 2026-12-02, the developer's own idea, from `ideas_for_new_traits_and_perks.md`)* | +10% hit chance with fist attacks (must be fully unarmed)<br>With blade weapons, **thrown blades included** (`Combat/Throwing_Weapons.md`): +20% hit chance, +20% damage, +10% critical chance and **+60% critical damage** | **−40% hit chance with every other weapon**, Blunt Melee included<br>Every weapon that is neither a blade nor a fist has **−95% critical chance and −95% critical damage**<br>Hit chance stays within the game-wide 5%–95% limits (`Combat/Targeting_System.md`) | Vastly increased natural proficiency with blades, partial proficiency with bare fists, and a real handicap with everything else |

**Design note:** built directly on top of the newly-confirmed Power Attack mechanic (`Combat/Power_Attacks.md`)
— rather than a generic damage trait, this one specifically doubles down on Power Attack's own existing
risk/reward shape (guaranteed damage now, vulnerability later) by making both sides of that trade more
extreme. Pairs directly with the **Crusher** perk below, which pushes the same trade-off in the opposite
direction — see that perk's own design note for how the two interact when taken together.

### Founding-Lineage Traits *(added 2026-07-25, marked for possible future renaming)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Reclaimer's Hands** | +15% Precision Maintenance & Repair specifically when working on pre-exile (real Upper-Earth-era) infrastructure — recognizing and restoring the long-maintained pre-exile stations, runways, and equipment the founding cities inherited (see `No_National_Stereotypes.md`: skilled exiles among the founding population, and records, research, equipment and techniques that cross the gap) | -10% effectiveness with purely Tepenian-developed systems the character's founding lineage never touched | Descended from a skilled 2564 founding-era exile (aviator, researcher, engineer) — a genuinely different lineage than the Upper Earth Defectors (who arrived ~250 years later, during the Long Night War); inherited real expertise without inherited context |

**Design note on this trait's origin:** grew out of the GPS-purposes-only law (`No_National_Stereotypes.md`):
a city's real-world station hands its 2564 exiles its physical infrastructure, records, research, equipment and
techniques, but never personnel, a tradition or institutional continuity, and any operational skill in a
founding story traces to *skilled exiles among the founding population itself* or is rediscovered from those
records. This trait is the player-facing expression of being descended from exactly one of those figures.

### Information/Cyber Warfare Traits *(added 2026-07-26, tentative — flagged for future review, not locked in)*

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Information Warfare** | +20% Hacking *(corrected 2026-07-28 — the original "+15% Electronic Warfare" referenced a skill that never existed in the real 25/26-skill list; Hacking, Calculation-governed, is the real skill closest to this trait's cyber-offense theme)*; unlocks a new offensive action, **Data Leak** — a NODE-adjacent debuff (Calculation + Investigation) that exposes a target's weakness rather than dealing direct damage (proposed: temporary DT/DR reduction, or disabling one of the target's tactical options for a turn) | -1 Humanity; using Data Leak costs standing with whoever gets exposed — a Faction & Reputation Management hit regardless of justification or outcome | Gemini-adjacent cyber-offense specialists — the hacker/information-warrior archetype, distinct from a straight Hacking skill investment |

**Design note:** grew out of the 2026-07-26 Information/Data skill restructure — "Data Leakage" was cut as its
own standalone skill (it read more like a tactic than an investable skill), on the understanding that whatever
trait or perk absorbed "Information Warfare" should be the thing that actually *enables* that tactic in play.
**Explicitly tentative — the developer confirmed the general idea but not this exact shape.** Numbers, the
debuff's precise effect, and even the trait-vs-perk placement itself are all open for revision before this is
considered final.

**Real production dependency, flagged 2026-07-25 — this trait's bonus is currently decorative, not
functional.** The founding-era reclamations that motivated it (Marambio, Santa Luce, Casey, etc.) are all
historical backstory, already resolved centuries before the game's present day — there's no *current*
pre-exile derelict infrastructure in the game yet for this trait's Precision Maintenance & Repair bonus to
actually apply to. See the matching flag in `Perks/World_and_Discovery_Perks.md`'s "Derelict's Eye" entry —
both need the same thing: at least one genuinely still-derelict, present-day-discoverable pre-exile site
built into real quest content, on the Byrd model (a site nobody claimed at founding, only found much later).
**Not designed yet — flagged, not solved.**

### Whole-Game Modifier Traits *(added 2026-11-17)*

Traits that change how every effect in the game works for the character, rather than trading one stat for another. Wild Wasteland, above, is the content-side cousin.

| Trait Name | Bonuses | Penalties | Thematic Fit |
|---|---|---|---|
| **Opposite Day** *(added 2026-11-17 — the developer's own idea. See its own dedicated file, `Opposite_Day_Trait.md`, for the full note and its eight open questions)* | **Every penalty in the game becomes a bonus**, lasting and capped exactly as the penalty would be without the trait (heavy armor's −3 Agility while worn becomes +3 Agility while worn; only an always-permanent penalty becomes a permanent bonus); **an enemy's critical hit heals instead of harming, any overflow healing the active companion** (ordinary hits do normal damage; on Hardcore Mode, overflow with nowhere to go heals the enemy; decided 2026-11-17) | **Every bonus becomes a penalty**, for the same duration (+20 Lockpick for 60 seconds becomes −20 Lockpick for 60 seconds); skill magazines and books become worthless; **healing damages** — repair items and well-meaning companions become the real threat; **the character's own crits heal the enemy**; environmental hazards deal the opposite damage type (fire deals cold); **XP, reputation, carry weight, AP costs, prices and the skill checks themselves are exempt**; every inverted effect is clearly marked to the player | High-knowledge, high-risk builds: whoever learns what normally hurts can turn the game's whole cost structure (heavy armor, harmful consumables) into power |
| **Deathproof** *(placeholder name; added 2026-11-19, the developer's own idea. See its own file, `Deathproof_Trait.md`, for the full note, the worked numbers and its questions: what counts as a death and adding over compounding decided 2026-11-19; deliberate dying deferred; the rest open)* | **Every death makes the character 1% stronger**: +1% HP, damage, DT and so on, stacking on every death **without any upper limit** (1,000 deaths: +1,000%) | **A permanent penalty to XP gained**: −50% at zero deaths, plus 0.5% per death, capped at **−95%** (reached at the 90th death); **every XP award still gives at least 1 XP** | The opposite of a death penalty: a slow-leveling character whose every failure leaves them tougher |
| **God Flips a Coin** *(added 2026-12-02, the developer's own idea, from `ideas_for_new_traits_and_perks.md`)* | **The player has a flat 50% critical chance**, overriding the normal critical chance | **So does every NPC in the game**<br>Every other critical-chance bonus or penalty (traits, perks, weapons, weak points) does nothing while this trait is taken; critical *damage* modifiers still apply<br>May be taken together with **Opposite Day**: half of every enemy's hits then heal the player, and half of the player's heal the enemy | Nobody knows when an attack is going to be a critical, theirs or anyone else's, but someone's day is going to be ruined |

**Design Note**: Traits are flavorful and double-edged, directly supporting different district playstyles and hidden path accessibility.

**Design note on the remaining gap, resolved 2026-07-24:** Might, Calculation, and Investigation previously didn't appear as any trait's *primary* bonus stat (only as penalties or conditional penalties) — the three Stat-Gap Traits above close this. Might and Nerve are still marked TENTATIVE pending their own MACHINE-stat design pass (see `TODO.md`).

**Current base-game trait count, corrected 2026-07-28:** **37 traits** (10 Base + 7 AP-Economy + 14 Fallout-Adapted + 3 Stat-Gap + 1 Combat-Specialization + 1 Founding-Lineage + 1 Information/Cyber Warfare); **38 as of 2026-11-17, with Opposite Day (+1 Whole-Game Modifier)**; **39 as of 2026-11-19, with Deathproof (placeholder name; +1 Whole-Game Modifier)**; **42 as of 2026-12-02, with Pacifist (+1 Base), Disciple of the Blade (+1 Combat-Specialization) and God Flips a Coin (+1 Whole-Game Modifier)**, well past the original 25 target — the previous "33" figure here was stale, predating the 4 FNV traits added 2026-07-28 (Wild Wasteland, Hot Tempered, Loose Cannon, Small Frame).
