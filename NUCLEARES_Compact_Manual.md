# NUCLEARES — Nuclear Power Engineering Guide & Operator's Manual

> **Game Version:** V 2.2.26.229  
>
> **Why this manual exists:** A nuclear power plant is ultimately an extraordinarily elegant steam engine—splitting heavy atoms to boil water, spinning copper magnets in a magnetic field, and turning the exhaust back into water so the cycle repeats safely for years. Every chapter below starts with **the real nuclear, thermal, or electrical physics** behind a system, then maps those principles directly onto the **exact *Nucleares* control panels, piping diagrams, and gameplay traps**, and finishes with an expanded **Real-World Comparison** showing where *Nucleares* mirrors actual Pressurized Water Reactors (PWRs) and where it takes creative liberties for gameplay.


**BONUS:** A letter from your future self:
Making tiny inputs and patiently waiting for things to settle (using time compression as needed) is the way to avoid riding the train with a nuclear mushroom in the background.

---

## Table of Contents
1. [Orientation: How a Nuclear Power Plant Works, Difficulty Levels & Control Room](#1-orientation-how-a-nuclear-power-plant-works-difficulty-levels--control-room)
2. [Plant Architecture, Three-Loop Isolation & Main Valve Map](#2-plant-architecture-three-loop-isolation--main-valve-map)
3. [The Reactor Core: Fission, Reactivity, Control Rods & Containment](#3-the-reactor-core-fission-reactivity-control-rods--containment)
4. [Nuclear Fuel, Burnup, Refueling & Operating Modes](#4-nuclear-fuel-burnup-refueling--operating-modes)
5. [The Pressurizer: Thermodynamics of Boiling & Subcooling](#5-the-pressurizer-thermodynamics-of-boiling--subcooling)
6. [Primary Coolant System, Charging/Makeup & Water Supply](#6-primary-coolant-system-chargingmakeup--water-supply)
7. [Steam Generators, Secondary Mass Balance & Drain System](#7-steam-generators-secondary-mass-balance--drain-system)
8. [The Condenser, Vacuum Physics & Steam Jet Air Ejectors](#8-the-condenser-vacuum-physics--steam-jet-air-ejectors)
9. [Steam Turbines, Synchronous Grid Connection, Resistors & Transformers](#9-steam-turbines-synchronous-grid-connection-resistors--transformers)
10. [Radiochemistry: Xenon-135 Poisoning, Boric Acid Shim & Truck Logistics](#10-radiochemistry-xenon-135-poisoning-boric-acid-shim--truck-logistics)
11. [Auxiliary Power, Weather, City Compliance, Audits & Meltdown Response](#11-auxiliary-power-weather-city-compliance-audits--meltdown-response)
12. [Operator Playbook: Complete Checklists & Emergency Diagnostics](#12-operator-playbook-complete-checklists--emergency-diagnostics)
13. [Visiting the Core: Walking Inside the Reactor Vessel](#13-visiting-the-core-walking-inside-the-reactor-vessel)

---

## 1. Orientation: How a Nuclear Power Plant Works, Difficulty Levels & Control Room

### The Big Picture: Splitting Atoms to Boil Water
Strip away the concrete domes, glowing gauges, and warning sirens, and a commercial **Pressurized Water Reactor (PWR)** does the exact same thermodynamic job as a coal or gas power plant: it heats water into high-pressure steam, expands that steam through a turbine coupled to an electrical generator, condenses the exhaust back into liquid water, and pumps it back to be boiled again (**the Rankine Cycle**).

What makes nuclear power unique—and why it demands every panel in your control room—are **four fundamental physical realities**:
1. **Radiation Containment:** Fission splits uranium nuclei into intensely radioactive fission products. The water touching the fuel must stay sealed inside a thick containment building and **never** reach the turbines or the outside environment.
2. **Subcooled High-Pressure Water:** Water in a PWR does two jobs simultaneously: it carries heat away (**coolant**) and slows fast neutrons down so they can split more uranium (**moderator**). If that water boils inside the core, cooling collapses and the reaction destabilizes. Therefore, the primary circuit is pressurized to **~160 bar** (160 times atmospheric pressure) so water stays liquid even at **320–350 °C**.
3. **Self-Sustaining Chain Reaction & Delayed Neutrons:** Unlike a furnace that goes dark the instant you cut the fuel valve, a reactor runs on a neutron population balance (**criticality**), poisoned (poison being a substance that **slows** the chain reaction) over hours by invisible fission products (**Iodine-135 → Xenon-135**) and governed by temperature feedback.
4. **Decay Heat Never Turns Off Instantly:** Even seconds after you slam every control rod all the way in (a **SCRAM**), radioactive fission products inside the fuel keep decaying and releasing **~6.5% of full thermal power**—tens to hundreds of megawatts of heat that will melt the core if cooling stops!

![Live Control Room Overview](manual_images/panel_control_room_live.jpg)
*Inside the Nucleares Control Room during live operation (293.7 MW): Weather Monitor (top left), Overhead Alarm Annunciator Panels (top center), Overhead 9-bay Reactor Power Board (top right), Reactor Core & Coolant System desks (bottom center), and Main Status / Service Compliance screen (bottom right).*

### Difficulty Levels & Simulation Depth
Difficulty is selected when creating a new game and saved per slot (up to **50 save slots**). **Tutorial** follows **Easy** rules except demand is −50%, repairs cost −50%, frozen time is free, chemistry is disabled, the city won't disconnect you, and external power has no scheduled outages.

| System / Rule | Easy | Normal | Advanced *(Most Realistic)* |
| :--- | :--- | :--- | :--- |
| **Reactor thermal model** | *Same as Normal* | Simplified (temp compensator ON) | **Realistic** (no compensator; fuel has real thermal inertia) |
| **Starting core** | *Same as Normal* | 1 fuel block, 1 rod bank (8 rods) | **3 fuel blocks, 3 rod banks (24 rods)** |
| **Decay heat after shutdown** | *Same as Normal* | 50% for 30 min | **6.5% for 120 min** (mirrors real post-SCRAM decay curve) |
| **Post-shutdown Xenon peak** | *Same as Normal* | None | **Peaks ~6 h after shutdown; clears by ~15 h** |
| **Boron vs. Iodine removal** | *Same as Normal* | Standard rate | **~40% of standard rate** |
| **Core maintenance temp** | *Same as Normal* | Standard | **Allowed below 130 °C; time skip allowed while cooling** |
| **Chemistry module** | *Same as Normal* | Optional | **Always ON** |
| **Torque stabilizer** | *Same as Normal* | Aggressive (±4% dead zone) | **Smoothed** (no fixed output hold) |
| **Demand curve** | **−25%** (with *Demand follows level*) | Full curve | *Same as Normal* |
| **City excess tolerance (+10%)** | **No limit** (city won't disconnect you for delivering excess power) | Applied (60-min buffer >110% → disconnect) | *Same as Normal* |
| **Out-of-sync grid breaker** | **No damage** | Equipment damage | *Same as Normal* |
| **Unauthorized supply cut** | **No license loss** | License loss after 12 h | *Same as Normal* |
| **NAEC Audits** | **None** | Every 5 days (from Day 10) + post-emergency | *Same as Normal* |
| **Prestige points** | **Daily per MWh + objectives** | Objectives + 65,500 audit bonus (≥90% demand met) | *Same as Normal* |
| **Repair costs** | **−25%** | Normal | *Same as Normal* |
| **Shutdown refusal** | **Never** | 1 in 5 refused (blocks rest of day) | *Same as Normal* |
| **Frozen time cost** | **5 pts / real sec** (free in Tutorial) | 50 pts / real sec | *Same as Normal* |
| **Crane with critical alarms** | **Enabled** | Locked | *Same as Normal* |
| **Analog meters without power** | **Work** | Do not work | *Same as Normal* |

### Essential Operator Interface & Navigation
- **Plant Map (`M`):** Map (note that it has multiple areas/pages and the live map shows only the area where you're currently at.)
- **Shortcut Guide (`H`):** Read it at least once, it's the only place where you will learn about tools like the Geiger counter or flashlight.
- **Cursor Mode (`ALT`):** Press `ALT` to toggle free cursor mode. Hold right-click on components to inspect them and show exact live numeric values on analog gauges.
- **Operator Tablet (`TAB`):** AO control, city communication, shop, etc.
- **Panel Activation Levers:** Grey/green-lit breaker levers tucked along the front desk edge of all control panels energize each panel and its sensors. If a section's gauges are dark, flip its desk lever up.
- **Live Plant Diagram Monitor & CCTV:** A CCTV console displays up to 4 split-screen security feeds across the plant. To switch specific camera in split-screen mode, type the screen number (1-4) first and then the camera number (e.g. 25 - show transformers (5) on screen 2)

---

## 2. Plant Architecture, Three-Loop Isolation & Main Valve Map

### The Physics: Defense-in-Depth Through Three Isolated Loops
Why doesn't a PWR simply boil water inside the reactor vessel and pipe that steam straight to the turbine? *Note: A Boiling Water Reactor [BWR] actually does that—meaning its turbine hall must be heavily shielded while running and its turbines/condensers require radiological controls (passing through "friskers" on the way out) and protective anti-contamination gear ("anti-Cs") during maintenance! Cleaner turbine maintenance (alongside the U.S. Navy's early adoption of PWRs for submarines) is a big reason the PWR became the world's most popular reactor design.* 
A **PWR** instead uses **three physically separate water loops** connected only by metal heat-exchanger walls:

1. **Primary Loop (Loop 1 — Orange: `L1A`, `L1B`, `L1C`):** Closed, high-pressure (**~160 bar**) liquid-water circuit completely inside the Containment Building. Primary Circulation Pumps (`A1/B1/C1`) push hot water (~320–350 °C) from the Reactor Core through thousands of metal tubes inside the Steam Generators and return cooled water to the core. **Radioactivity stays trapped inside Loop 1.**
2. **Secondary Loop (Loop 2 — Green: `L2A`, `L2B`, `L2C`):** Closed, lower-pressure (**~60 bar** at the Steam Generators, dropping to **~0.1 bar vacuum** in the Condenser) two-phase steam/water cycle. Clean water boils on the *outside* of the Steam Generator tubes, expands through **Turbines A/B/C** (or skips them through **Red Bypass** pipes), condenses back into liquid water in the Condenser, and is pumped back to the Steam Generators by **Secondary Circulation Pumps (`A2/B2/C2`)**.
3. **Tertiary Cooling Loop (Loop 3 — Blue: `D1 Pump`):** Open evaporative heat-rejection loop. Cold water from the **Cooling Tower** basin flows through tubes inside the Condenser, absorbing the latent heat of condensation from the exhaust steam and carrying that waste heat up into the cooling towers to evaporate into the sky as a clean white water-vapor plume.

![Complete Nucleares Piping and Plumbing Diagram](full_diagram.png)
*Complete piping and plumbing schematic of the Nucleares plant (diagram: KerBallOne). Trace every pipe from the unlimited External Water Source (bottom right) through the Tunnel, Chemical & Loading rooms (bottom left), Containment Room L0 (top left), Turbine Hall L3 (top right), and Condenser Room L0 (center right).*

### Reading the Control Room Loop Overview & Main Valve Panel

![Loop Overview & Main Valve Panel](manual_images/panel_loop_overview.jpg)
*Control Room — Loop Overview screen and color-coded 3-position isolation valve selectors (`A1–C6`, `RCV`, `CST DRAIN`). Switch colors mirror the pipe colors on the mimic display.*

> **Golden Valve Rule (Motor Protection):** Every motorized isolation valve has a 3-position switch: `OPEN` / `OFF` / `CLOSE`. **Always snap the switch back to `OFF`** the instant a valve reaches `100%` or `000%`! Leaving a switch energized in `OPEN` or `CLOSE` wastes auxiliary power and burns out the hydraulic actuator motor (especially if the valve is corroded or stuck).

| Pipe Color | Valve IDs | Exact Plumbing Path | Normal Power Ops |
| :--- | :--- | :--- | :--- |
| **Orange (Primary)** | `A1`, `B1`, `C1` | Reactor Core hot outlet → Primary Pump (`A1/B1/C1`) suction | **`100%` (active loops)** |
| **Orange (Primary)** | `A3`, `B3`, `C3` | Primary Pump discharge → Steam Generator primary tube inlet | **`100%` (active loops)** |
| **Orange (Primary)** | `A2`, `B2`, `C2` | Steam Generator primary outlet → Reactor Core cold return | **`100%` (active loops)** |
| **Blue (Primary Inventory)** | `RCV VALVE` | Recirculation / letdown line: Primary Loop → Primary Storage Tank (`CST`, 150 kL) | **`000%` (closed)** |
| **Blue (Primary Inventory)** | `CST DRAIN VALVE` | Drains Primary Circuit Storage Tank (`CST`) to purge line | **`000%` (closed)** |
| **Green (Secondary)** | `A4`, `B4`, `C4` | Steam Generator steam dome → Main Steam Control Valve (MSCV) → Turbine (`A/B/C`) | **`100%` (active loops)** |
| **Green (Secondary)** | `A5`, `B5`, `C5` | Turbine (`A/B/C`) exhaust → Condenser steam inlet | **`100%` (active loops)** |
| **Green (Secondary)** | `A6`, `B6`, `C6` | Condenser hotwell outlet → Secondary Circulation Pump (`A2/B2/C2`) suction | **`100%` (active loops)** |

### Operator Intuition & Common Pitfalls
- **Loop C Starts First:** On a standard 1-loop start, **Loop C (`C1–C6`)** is your active loop (Loops A and B appear dimmed until purchased and installed). Confirm all six active valves read `100%` before starting pumps!
- **Never Leave `RCV` Open During Hot Ops:** Opening `RCV` bleeds pressurized primary coolant out of the core into the 150 kL Primary Storage Tank—dropping primary pressure/level and risking thermal damage to the storage tank if drained hot. Use `RCV` intentionally (e.g., to make room in a full primary loop before dosing boric acid).
- **Manual Valve Override:** If an automated motorized valve loses power or its motor fails, walk to the physical valve, flip its local motor-bypass lever, and turn the handwheel manually (works on unpowered/damaged actuators, though not on severely corroded stuck valves).
- **Pipe Flow Caps:** Every pipe has a physical flow ceiling. The **Steam Generator Power** upgrade specifically enlarges your loop pipes (primary loop up to ~1,200 L/min, steam line to turbine, and turbine exhaust). Pushing a pump past a pipe's flow cap won't burst the pipe, but yields zero extra flow while increasing wear and electricity use.

> ### Real-World Comparison: Inside an Actual PWR Power Station
> ![Real-World PWR Schematic](manual_images/pwr_diagram.png)
> *Three-loop Pressurized Water Reactor schematic: Primary loop inside containment (left), Steam Generator, Steam Turbine & Electrical Generator (center), Condenser & Feedwater return, and Cooling Tower tertiary loop (right). (Source: TVA / Wikimedia Commons, Public Domain)*
>
> ![Palisades PWR Nuclear Power Station Architectural Cutaway](manual_images/palisades_pwr_cutaway.jpg)
> *Architectural cutaway of the real Palisades PWR (Michigan, USA, 805 MWe): Compare its circular prestressed-concrete Containment Building (#1), Polar Crane (#5), Reactor Vessel (#11), Steam Generators (#6), Pressurizer (#19) & Quench/Relief Tank (#20), Turbine-Generator Hall (#47–48), Control Room (#44), Spent Fuel Pool (#32), Boric Acid Tanks (#77), and Emergency Diesel Generators (#84) directly against the layout you walk through in Nucleares! (Source: Nuclear Engineering International, 1970)*
>
> - **Gate Valves vs. Regulating Valves:** Real nuclear plants make a strict engineering distinction between **isolation gate valves** (which are run *only* 100% open or 100% closed—throttling a gate valve half-open causes vibration and disc erosion) and **control/regulating valves** (such as MSCVs, Bypass, and Pressurizer Spray valves, engineered with specialized trim to throttle flow smoothly). That is why `A1–C6` in *Nucleares* are kept strictly at `100%` or `000%` while `MSCV` and `BYPASS` have percentage dials!

---

## 3. The Reactor Core: Fission, Reactivity, Control Rods & Containment

### The Physics: Criticality, Moderation, Delayed Neutrons & Feedback
Inside the thick steel **Reactor Pressure Vessel (RPV)** sit uranium dioxide ($\text{UO}_2$) fuel assemblies submerged in pressurized water. Understanding four nuclear physics concepts makes the entire Reactor Core panel intuitive:

1. **Thermal Neutrons & Moderation:** When a $^{235}\text{U}$ nucleus absorbs a slow ("thermal") neutron, it splits into two lighter **fission fragments** (releasing ~200 MeV of kinetic heat energy) plus **2 to 3 fast neutrons**. Ironically, fast neutrons zip right past other $^{235}\text{U}$ atoms without splitting them. **Light water ($\text{H}_2\text{O}$)** acts as the **moderator**: hydrogen nuclei (single protons, nearly the exact mass of a neutron) bounce off fast neutrons like billiard balls, slowing them down to thermal energies so the chain reaction can continue.
2. **Criticality ($k_\text{eff}$) & Reactivity ($\rho$):**
   - **Subcritical ($k_\text{eff} < 1$, `COOL`):** Each generation produces fewer neutrons than the last → reactor power falls toward zero.
   - **Critical ($k_\text{eff} = 1$, `CONSTANT`):** Exactly one neutron from every fission triggers one new fission → **power stays perfectly steady** (whether at 1 MW or 1,000 MW!). Notice a crucial truth: **control rod position sets the *rate of change* of power (reactivity), not a fixed power level!** To raise power, you pull rods slightly (`HEAT` / supercritical), wait until power/temperature reaches your target, and then push rods **back to the critical balance point (`CONSTANT`)** to hold steady.
   - **Supercritical ($k_\text{eff} > 1$, `HEAT`):** Neutron population grows exponentially → temperature and power climb rapidly.
3. **Delayed Neutrons — Why Humans Can Control a Reactor:** Over 99.3% of fission neutrons appear instantaneously (**prompt neutrons**, in $\sim 10^{-14}$ s). If those were the only neutrons, a slightly supercritical reactor would double in milliseconds—impossible for any mechanical rod to catch. Fortunately, **~0.65% of neutrons are *delayed neutrons*** emitted seconds to minutes later by decaying fission fragments! Keeping the reactor slightly below prompt criticality stretches the average neutron lifetime from microseconds to seconds, giving operators and rod motors plenty of time to react smoothly.
4. **Negative Temperature Coefficient (NTC) — Nature's Built-In Thermostat:** In a PWR, as primary water gets hotter, it expands and becomes **less dense**. Fewer water molecules between fuel pins mean less neutron moderation, which **automatically lowers reactivity** and brakes the chain reaction! *(Conversely, injecting cold water or suddenly overcooling the primary loop makes the water denser, increases moderation, and causes a **positive reactivity spike**!)*
5. **Control Rods (Neutron Poisons):** Rods made of neutron-hungry materials (silver-indium-cadmium, boron carbide, or hafnium) soak up thermal neutrons before they reach uranium. Inserting rods (`100%`) kills reactivity; withdrawing them (`000%`) frees neutrons for fission.

### Control Room Panel: Reactor Core & Control Rods

![Reactor Core & Control Rods Panel](manual_images/panel_reactor_core.jpg)
*Control Room — Reactor Core & Control Rods panel: Vessel Pressure, Internal Temp, Inlet/Outlet flow, Integrity, Xenon-135 & Iodine-135 charts, Reactivity, Control Rod Temp, Efficiency Factor, 9 Control Rod Banks, Operative Level, Emergency Stop / Reset Logic / Secure Core, Rod Height keypad, Bank switches, SCRAM, and Motor Power.*

![Live Reactor Core & Xenon/Iodine Gauges](manual_images/panel_core_live_xenon.jpg)
*Close-up during live operation (`185 bar`, `350 °C`): Notice Reactivity centered on `CONSTANT`, healthy `CONTROL ROD TEMPERATURE`, high `EFFICIENCY FACTOR`, and live strip-chart histories for Xenon-135 and Iodine-135.*

![Overhead Reactor Power Board](manual_images/panel_reactor_power_board.jpg)
*Overhead **Reactor Power Board** mounted above the Main Status Screen: 9-bay spatial core display showing live bay power (orange) and control rod absorption (green), overall **Reactivity** (`+0.01 STABLE`), **Neutron Absorbers** (`XENON-135`, `IODINE-135`, and `BORON` in PPM), and per-bay `FUEL`, `POWER`, and `RODS` bars.*

#### Reading Every Core Instrument & Switch
- **Primary Core Telemetry:**
  - `VESSEL PRESSURE`: 0–320 bar (**target green band ~160 bar**; can settle up to ~192 bar during hot operation).
  - `INTERNAL TEMPERATURE`: 0–700 °C (**green band ~350 °C**; measures primary coolant temperature around the core—if vessel water volume is too low, readings become unreliable or drop to `0 °C`!).
  - `INLET` / `OUTLET [L/M]`: Primary flow entering and leaving the core. `CORE INLET` averages active loops weighted by flow (idle loops do not drag down the reading).
  - `INTEGRITY`: Independent wear/damage meters for `CORE` and `CONTROL RODS` *(typically ~2 game weeks between core maintenance stops)*.
  - `REACTIVITY`: Trend gauge (`COOL` ← `CONSTANT` → `HEAT`)—your primary piloting instrument!
  - `CONTROL ROD TEMPERATURE` (`0–795 °C`) & **`EFFICIENCY FACTOR` (`0–100`)**: `Efficiency Factor` measures how effectively your control rods still absorb neutrons. **CRITICAL TRAP:** As control rods degrade/wear, `Efficiency Factor` drops. If `Efficiency Factor` falls **below ~95** with fresh fuel loaded, **even `100.0%` fully inserted rods behave like partially withdrawn rods**, and the core can stay reactive! Replace worn rods before `Efficiency Factor` drops into the low 90s.
- **Core Status Lights & Safety Logic:**
  - Desk status-light cluster (left of `ALL SET`): `DANGER`, `CRITICAL MASS` (self-sustaining chain reaction achieved), `CORE REACTIVE` (active fission), **`STEAM LEVEL`** (primary-circuit vapor indicator: yellow = steam voids detected, red = critical voiding!), `MAINTENANCE`, and **`VENT VALVE`** (illuminates while `VENT CORE VALVE 01` is open). The **overhead Reactor Core annunciator board** above the console mirrors these with dedicated **`STEAM DETECTED`**, **`HIGH STEAM LEVEL`**, and **`SATURATION MARGIN LOW`** alarm tiles.
  - `OPERATIVE LEVEL` (`LOW` / `NORMAL` / `EXCESS`): Indicates nominal operating band *(you can safely deliver low-demand power at cooler ~250–300 °C core temperatures even if `LOW` illuminates)*.
  - `ALL SET`: Confirms startup prerequisites are met.
  - **`SCRAM`** vs. **`STOP REACTION / EMERGENCY STOP`**:
    - `SCRAM` immediately inserts all unlocked rods regardless of bank selection or power (also available via physical **manual SCRAM levers** mounted directly on each bank's drive motor inside containment).
    - `EMERGENCY STOP` scrams the core **and** broadcasts an official emergency shutdown notice to the city (never refused, but triggers an NAEC audit on Normal/Advanced). Automatic trip conditions must persist **1–2 game minutes** before triggering (explosions trip immediately).
  - **`RESET LOGIC` & `SECURE CORE`:** Press `RESET LOGIC` to clear latched trip/emergency-stop interlocks once conditions return to safe margins. `SECURE CORE` illuminates green when the core is safely shut down and cooled (required for time acceleration/fast-forward; on *Advanced*, core maintenance is unlocked below **130 °C** and time skip is permitted while cooling).
- **Control Rod Banks (9 Banks × 8 Rods = 72 Rods Max):**
  - Bank positions mirror the 9 fuel bays (`BANK 1` center, `BANK 2–9` perimeter). `100` = fully inserted (minimum power); `000` = fully withdrawn (maximum power).
  - **Individual Rod LEDs:** Green = normal (or deformed while stopped) | Gray = empty slot | Yellow = moving | **Magenta = heat-deformed (moves at half speed)** | **Red = thermally locked (>110% max temp — CANNOT move even on SCRAM!)**.
  - **`CONTROL ROD BANKS` Switches (`01–09` + Red Master):** Only banks switched `ON` respond to `ROD HEIGHT` keypad commands (`0.1%` precision; **`HOLD`** freezes movement immediately). Remember to enable Banks 1–3 on *Advanced* starts!
  - **`CONTROL ROD MOTOR POWER`:** Adjusts electrical drive `WATT` / `% NOMINAL`. Higher power moves rods faster but accelerates motor wear—keep around **~25%** for routine ops, raising only in emergencies.

### Containment Building & Radiation Defense-in-Depth

![Containment Building Panel](manual_images/panel_containment.jpg)
*Control Room — Containment Building panel: Radiation gauge, 4-digit counter & hourly average desk chart, Internal Temp (`0–1800 °C`), Integrity, `RADIATION CONTAINED/RELEASED`, and Access/Floodgate status lights.*

![View into the Containment Hall](manual_images/view_containment_hall.jpg)
*View from the Control Room observation window into the Containment Hall: Core Outer Vessel (Core Pool) in the foreground, Steam Generator & Pressurizer to the right, and the yellow Operational Crane spanning the upper bay.*

- **Why Containment Exists:** Nuclear safety relies on **four concentric physical barriers** between fission products and the outside world: (1) the $\text{UO}_2$ ceramic fuel pellet matrix, (2) sealed Zircaloy cladding tubes, (3) the heavy steel Reactor Pressure Vessel & primary piping, and (4) the reinforced concrete **Containment Building** itself.
- **Monitoring Containment in *Nucleares*:** Watch `RADIATION`, `INTERNAL TEMPERATURE` (note: AO also checks actual fuel/vessel temperature during alarms), `INTEGRITY`, and confirm `RADIATION CONTAINED` stays green with all four gate indicators (`CORE ACCESS GATE OPEN`, `UPPER CORE ACCESS GATE OPEN`, `CORE FLOODGATE OPEN`, `UPPER CORE FLOODGATE OPEN`) dark during active operation. Leaving containment gates or control-room window shutters open allows radiation leaks to spread across rooms!

### Operator Intuition & Common Pitfalls
- **Pilot the `REACTIVITY` Needle, Not Temperature:** Because the fuel and 250 kL of water have massive thermal inertia (especially on *Advanced*), temperature lags behind reactivity. Move rods in **tiny increments (0.5%–2.0%)**, wait for `REACTIVITY` to settle back onto `CONSTANT`, and let temperature glide gently to target. Chasing temperature directly causes wild roller-coaster oscillations.
- **Never Let Control Rod Temp Hit Red:** Once rods lock red (>110% max temp), **even `SCRAM` fails**—you are left fighting with boric acid injection, primary cooling, or the emergency crane.
- **Keep `STEAM LEVEL` Completely Dark:** Steam bubbles inside the core both destroy heat transfer and strip away moderation. Keep `WATER TEMP` comfortably below `SATURATION TEMP` (Section 5).

> ### Real-World Comparison: Reactor Vessel, Control Rods & Containment
> ![PWR Reactor Vessel Head](manual_images/reactor_vessel_head.jpg)
> *Real PWR Reactor Pressure Vessel (RPV) closure heads showing the forest of Control Rod Drive Mechanism (CRDM) nozzles on top. (Source: US NRC / Wikimedia Commons)*
>
> - **Fail-Safe Gravity SCRAM:** Real PWR control rods hang from electromagnets above the core. Cutting power—whether from an operator SCRAM switch, an automatic safety trip, or a total blackout—instantly de-energizes the magnets so gravity drops every rod fully into the core in **~2 seconds**.
> - **Negative Void & Temperature Feedback:** Western PWRs are legally mandated to have negative void and moderator temperature coefficients—meaning boiling water *always* shuts down fission. By contrast, the Soviet RBMK reactor at **Chernobyl (1986)** used solid **graphite** as its moderator and water only as a coolant; when its water boiled into steam, neutron absorption dropped while graphite kept moderating, creating a catastrophic **positive void coefficient** that caused power to spike 100× nominal in seconds!
> - **Prestressed Containment Domes:** Real PWR containment domes are 1–1.5 m thick steel-lined, prestressed concrete cylinders engineered to withstand both the full flash-steam pressure of a ruptured primary pipe (a **Large-Break LOCA**) and external impacts, equipped with containment spray systems to condense escaping steam.

---

## 4. Nuclear Fuel, Burnup, Refueling & Operating Modes

### The Physics: Uranium Dioxide Fuel & Burnup
Natural uranium is 99.3% non-fissile $^{238}\text{U}$ and only 0.7% fissile $^{235}\text{U}$. PWR fuel is **lightly enriched to ~3%–5% $^{235}\text{U}$**, pressed and sintered at >1,700 °C into hard, fingertip-sized ceramic pellets of **uranium dioxide ($\text{UO}_2$, melting point ~2,800 °C)**, stacked inside sealed **Zircaloy** metal tubes backfilled with pressurized helium for heat conduction, and bundled into rigid square fuel assemblies.

As a reactor operates, fissile $^{235}\text{U}$ is consumed and neutron-absorbing fission products accumulate—a process called **fuel burnup** (measured in real reactors in gigawatt-days per metric ton of uranium, $\text{GWd/tU}$). Over an 18–24 month fuel cycle, the core's excess reactivity gradually shrinks, so operators steadily dilute boric acid (and adjust control rods) until the fuel can no longer sustain full power and must be replaced.

### Control Room Panel: Fuel Handling & Operating Modes

![Fuel Handling Panel & Operating Modes](manual_images/panel_fuel.jpg)
*Control Room — Fuel panel: 9 fuel bays, Thermal Power / Electric Power live chart, Thermal Efficiency & Thermal Factor gauges, desk `FUEL PROTOCOL` card, hazard-striped `THERMAL CONTROL` safety switch, piston/hatch actuators, and `OPERATING MODE` selector.*

#### Panel Controls & Mechanics
- **The 9 Fuel Bays (Bay 1 center, Bays 2–9 perimeter):** Each bay consists of an **Upper Safe Zone** and a **Lower Decomposition Zone** separated by a hydraulic piston and armored hatch.
  - **Bay Icons:** Black = empty | White/trefoil = fuel block lowered in core | Red = block raised into Safe Zone | Grey = moving.
  - **3 `HATCH` Status Lights:** `SAFE` (piston raised, compartment sealed from core coolant), `OPEN` (hatch open for crane insertion/extraction), `SHUT` (hatch closed).
  - **Fuel Classes:** Higher-tier **Class B** fuel offers great longevity and balanced power; **Class C** fuel burns hotter *and* depletes noticeably faster—most experienced operators stick with Class B unless chasing extreme late-game demand peaks.
  - **Burnup Behavior in *Nucleares*:** Lowering a fresh fuel block into the Decomposition Zone breaks its seal, initiating burnup (roughly 1 unit per game minute, lasting ~3–4 game weeks per cell, with only ~1% sensitivity to higher operating temperature). Keep track of remaining usable core energy using the **`THERMAL FACTOR`** gauge!
- **Performance Gauges & Graphs:**
  - `THERMAL POWER / ELECTRIC POWER`: Live comparison chart—the thermal curve reflects **actual heat transferred to the Steam Generators**.
  - **`THERMAL FACTOR`**: Your most practical fuel-life gauge—represents the total remaining equivalent fuel capacity across loaded bays and directly governs maximum achievable steam output at normal core temperatures.
  - `THERMAL EFFICIENCY`: Displays electric-to-thermal ratio (informational; rises naturally at higher load—real PWRs achieve ~32%–34% net thermal efficiency).
  - *(Note: The dark screen on the far left of the Fuel panel is the fuel status terminal, logging the last 200 load/unload sequence messages.)*
- **Safety Interlocks & Switches:**
  - **Hatch Opening Prerequisites (`SAFE TO OPEN` illuminated):** (1) **Core Outer Vessel (Core Pool)** drained to **≤50%** (so water cannot flood the open bay!), (2) piston raised (`RAISE PISTON / UNLOAD FUEL` → `SAFE` lit), and (3) fuel block cooled to **≤60 °C** (for spent fuel >30% fill with broken seal, must also be in `SHUTDOWN` mode).
  - **`THERMAL CONTROL` (`ON` / `OFF`, yellow-black hazard switch):** Enforces the 60 °C thermal safety lock. Flipping it `OFF` overrides the temperature interlock so you can lift a hot fuel cell in an emergency—**dangerous!** Raising an overheated cell risks blowing out bay isolation caps and triggering hazard alarms.
  - **`APPLY TO ALL BAYS` (`ON`/`OFF`):** Mirrors piston/hatch commands to all 9 bays simultaneously—**keep `OFF` during normal refueling!**
  - **`OPERATING MODE` Selector:**
    - `SHUTDOWN`: Required for spent fuel removal; pauses AO core/pressurizer automation.
    - `NOMINAL`: Standard power operations (required for reactor startup).
    - `MAXIMUM`: Widens alarm thresholds for peak surges (cannot initiate startup in Maximum mode).

### Operator Intuition & Common Pitfalls
- **Never Open a Hatch Before Draining the Core Pool:** The Core Pool (150 kL) surrounds the upper reactor vessel as a biological radiation shield. Drain it to ≤50% using `CORE POOL PUMP → REMOVE` until `SAFE TO OPEN` glows, then refill it to 100% before going critical again!
- **Check `FUEL PROTOCOL` Right on the Desk:** All 9 steps of safe loading/unloading are printed on the yellow card next to `THERMAL CONTROL` (also summarized in Section 12D).
- **Overheated Fuel Deforms:** Letting fuel severely overheat can physically deform the block so the piston cannot retract it until you shut down and run maintenance.
- **Automated Crane Tasks Beat Manual Crane:** Use the Tablet **Operational Tasks / Crane** app to insert/remove fuel blocks and load spent fuel into disposal casks (remember to open the spent fuel cask first!). Automated control-rod loading automatically selects the newest rods in storage.

> ### Real-World Comparison: Refueling a Real PWR
> ![PWR Nuclear Fuel Assembly](manual_images/fuel_assembly.jpg)
> *Real PWR fuel assembly: ~200–289 precision-spaced Zircaloy fuel rods packed with UO₂ ceramic pellets, roughly 4 meters tall and weighing ~650 kg each. (Source: US NRC / Wikimedia Commons)*
>
> - **No Online Refueling in Commercial PWRs:** Real PWRs do **not** have isolated piston bays! Because the entire Reactor Pressure Vessel sits at 155–160 bar, a real PWR must shut down completely every **18 to 24 months**, cool down, depressurize, unbolt the massive RPV head (held by ~50 giant studs), flood the refueling cavity with borated water (for radiation shielding), and swap out one-third of the core underwater using a refueling bridge crane—shuffling partially burned assemblies inward to flatten power distribution. *(Online refueling while running is instead a hallmark of Canadian **CANDU** pressurized heavy-water reactors and British AGRs!)*

---

## 5. The Pressurizer: Thermodynamics of Boiling & Subcooling

### The Physics: Saturation Temperature, Subcooling & The Steam Cushion
Why does water boil at 100 °C on your kitchen stove, at 95 °C atop a mountain, and **not until 347 °C** inside a PWR? Because a liquid's boiling point—its **Saturation Temperature ($T_\text{sat}$)**—rises steeply with pressure:

| Absolute Pressure | Water Boiling Point ($T_\text{sat}$) | Where You See It in a PWR |
| :--- | :--- | :--- |
| **0.1 bar** *(90% vacuum)* | **~45.8 °C** | **Condenser** (exhaust steam condenses easily!) |
| **1.0 bar** *(sea level)* | **100.0 °C** | Open air / boiling pot |
| **60 bar** | **~275.6 °C** | **Steam Generator secondary side** (boils vigorously!) |
| **155–160 bar** | **~345–347 °C** | **Primary Loop & Pressurizer** (liquid water up to ~320–340 °C!) |
| **192 bar** *(1.2× nominal)* | **~362 °C** | High-temp *Nucleares* primary operating equilibrium |
| **220.6 bar** *(critical point)* | **374.0 °C** | Physical critical point of pure water (liquid/steam boundary vanishes) |

The difference $T_\text{sat}(P) - T_\text{water}$ is your **Subcooling Margin**. As long as primary water stays safely below $T_\text{sat}$, it remains dense, incompressible liquid—great for cooling and neutron moderation.

**How does the Pressurizer hold 160 bar when liquid water is nearly incompressible?** By keeping a vertical surge tank (connected to the primary hot leg) **half-full of liquid water (~50%–60%) topped by a cushion of saturated steam**:
- **To Raise Pressure:** Submerged electric **heaters** boil water inside the pressurizer → more steam enters the upper dome → pressure rises across the *entire* primary loop.
- **To Lower Pressure Gently:** The **Spray Valve** taps cooler water from the cold leg (`Pump C1`) and mists it through the steam dome → steam condenses back into liquid → pressure drops smoothly *without* losing primary water mass.
- **To Absorb Thermal Expansion ("Insurge" & "Outsurge"):** When core temperature rises, all 250 kL of primary water expands thermally. Without a compressible steam bubble, that tiny expansion would shatter the steel vessel! Instead, expanding water surges **up into the pressurizer** (raising `FILL LEVEL` and compressing the steam cushion). When the core cools, water contracts and flows back out (**outsurge**).
- **Last Resort — Relief Valve & Pressurizer Relief Tank (PRT):** If spray cannot stop an overpressure spike, the **Vent / Relief Valve** discharges steam into the **Pressurizer Relief Tank**—a water-filled quench tank inside containment that condenses the radioactive primary steam so it never escapes into the containment atmosphere.

### Control Room Panel: Pressurizer

![Pressurizer Control Panel](manual_images/panel_pressurizer.jpg)
*Control Room — Pressurizer panel: Fill Level, Pressure, Water Temperature vs. Saturation Temperature & subcooling margin bar, live Pressurizer + Relief Tank schematic, Heating Power & Relief Tank Pressure gauges, Thermostat, Heaters, Vent, and Cooling (Spray) valves.*

#### Panel Instruments & Controls
- **`FILL LEVEL` (`0–120%`):** Target **~50%–60%** (green center band).
  - **Too Low (`DRY HEATERS`):** Exposing energized heaters damages them quickly (repairing heaters incurs wear costs; below 1% integrity they fail).
  - **Too High ("Going Solid" at 100%):** Eliminates the steam cushion—even minor temperature bumps cause violent pressure spikes!
- **`PRESSURE` (`0–320 bar`):** Target **~160 bar** (`NOMINAL PRESSURE` lit).
- **`WATER TEMPERATURE` vs. `SATURATION TEMPERATURE`:** Directly compares your primary coolant temperature against the live boiling point at current pressure, paired with a color-coded subcooling margin bar. An alarm sounds immediately if `WATER TEMP` crosses `SATURATION TEMP`.
- **Live Pressurizer Schematic & Relief Tank Gauges:** Traces `Loop C - hot leg` (surge line), `Loop C - cold leg` (`Pump C1` → `Spray`), `Pressurizer`, `Relief` valve → **`Relief tank (%)`** → `Vent` valve, plus `HEATING POWER (%)` and **`RELIEF TANK PRESSURE` (`0–120 bar`)**.
  - **Draining the Relief Tank:** If emergency venting fills or pressurizes the Relief Tank, walk to the physical **Pressure Relief Tank** inside Containment Room L0 (see `diagram_primary_core.png` in Section 6) and open its **manual drain/vent valve**!
- **Heater & Valve Controls:**
  - `HEATERS` (`ON`/`OFF`) + `HEATING POWER` (`LOW` / `MEDIUM` / `HIGH`).
  - `PZR THERMOSTAT` (`ON`/`OFF` + `ACTIVE THERMOSTAT`): Cuts heaters automatically above 101% of operating temperature. **Monitors temperature ONLY—NOT pressure or fill level!**
  - `PZR COOLING VALVE` *(Spray Valve, `OPEN`/`OFF`/`CLOSE`)*: Your first tool for trimming high pressure gently without wasting primary water (always return switch to `OFF` once positioned; valve speeds scale with `FAST`/`FASTEST` time compression).
  - `PZR VENT VALVE` *(Relief Valve, `OPEN`/`OFF`/`CLOSE`)*: Rapid pressure dump into the Relief Tank for emergencies (return to `OFF` immediately when done!).

### Operator Intuition & Common Pitfalls
- **Pressurize BEFORE Going Critical:** Always bring the Pressurizer to **~350 °C / 160 bar** (`NOMINAL PRESSURE` + `NOMINAL TEMPERATURE` illuminated) *before* withdrawing control rods! Starting a cold, unpressurized core boils the primary loop at 100 °C.
- **Understanding the `192 bar` Ceiling:** In *Nucleares*, when the reactor runs hot (~350–390 °C), primary expansion pushes water into the pressurizer and pressure naturally climbs toward **1.2× nominal (~192 bar)**—the exact threshold where pressurizer pressure pushes excess water back into the core (with `PZR VENT VALVE` closed). Seeing ~192 bar at high core temperature is normal simulator equilibrium, not a stuck gauge!
- **Don't Trust `PZR THERMOSTAT` Alone for Overpressure:** Because the thermostat only turns heaters off above target temp, it cannot relieve pressure spikes driven by a hot core surge—use `PZR COOLING VALVE` (spray) first, and lower core power.

> ### Real-World Comparison & The Three Mile Island Lesson (1979)
> ![PWR Pressurizer](manual_images/pressurizer.jpg)
> *A real PWR pressurizer vessel being rigged into a containment building—a towering forged-steel cylinder standing ~12–16 meters tall. (Source: Wikimedia Commons)*
>
> - **Remarkably Faithful Topology:** *Nucleares* reproduces every core component of a real PWR pressure-control system: hot-leg surge line, cold-leg spray from a primary pump discharge, submerged electric heaters, Pilot-Operated Relief Valve (PORV), and a **Pressurizer Relief Tank (PRT)** inside containment.
> - **The Historic Three Mile Island Lesson (1979):** During the TMI-2 accident, the pressurizer's relief valve (PORV) stuck open after a turbine trip, silently bleeding primary water into the Pressurizer Relief Tank until its rupture disc blew. Yet because steam bubbles formed in the reactor vessel and pushed water *up* into the pressurizer, the control room's **Pressurizer Fill Level gauge read nearly 100% full** even while the reactor core itself was uncovering and melting! Operators misread the high pressurizer level as "too much water" and throttled back emergency core cooling—a mistake that forever changed nuclear training to focus on **Subcooling Margin (`WATER TEMP` vs `SATURATION TEMP`)**, the exact gauge *Nucleares* puts right on your Pressurizer panel!

---

## 6. Primary Coolant System, Charging/Makeup & Water Supply

### The Physics: Forced Convection, Inventory Control & Biological Shielding
Splitting uranium releases enormous heat inside a compact volume. The **Primary Coolant System** removes that heat continuously via **forced convection**: high-capacity **Reactor Coolant Pumps (RCPs)** drive pressurized liquid water upward through the hot fuel assemblies (absorbing thermal energy and rising by $\Delta T \approx 25\text{--}35\,^\circ\text{C}$), out the **hot leg** into the Steam Generators, and back through the **cold leg** into the bottom of the reactor vessel.

Alongside main circulation, every PWR requires a **Charging & Volume Control System** to:
- **Fill and maintain primary water inventory** (compensating for leaks, venting, or thermal contraction during cooldown).
- **Supply ultra-pure demineralized water** from external reservoirs through storage tanks into the primary circuit, chemical treatment tanks, and shielding pools.
- **Maintain biological shielding water** around the reactor head (**Core Outer Vessel / Core Pool**) to absorb escaping gamma rays and fast neutrons.

![Primary Core, Pressurizer & Water Supply Plumbing Diagram](manual_images/diagram_primary_core.png)
*Zoomed primary-side schematic from `full_diagram.png`: Core Vessel (250 kL), Core Outer Vessel / Core Pool (150 kL), Core Pool Coolant Tank (80 kL), Primary Circuit Coolant Tank (150 kL), manual distribution valves `M02`/`M03`, `RCV`, Pressurizer (1200 L) + Pressure Relief Tank, and Primary Loops A/B/C (`A1–C3` + Primary Pumps → Steam Generators).*

### Control Room Panels: Coolant System, Freight Console & Charging System

![Coolant System & Freight Pump Console](manual_images/panel_coolant_freight.jpg)
*Control Room — Coolant System panel: Core Inlet, Moderation Level, Core Vessel (`2500 × 100 = 250 kL`), Overall %, Circulation Pump Status Matrix, live Primary Circuit diagram, 5 Tank/Pool gauges, Freight Pump Console (`M01–M03` indicators + `CORE POOL PUMP`), and Primary Pump Speed controls.*

![Charging System & Truck Unloading Panel](manual_images/panel_charging_system.jpg)
*Control Room — Charging System mimic screen & desk `LOADING CIRCUIT PROTOCOL`: Water Supply (`R00` → Reservoir → `R01` → `M01/M02/M03`) and Chemical/Diesel Truck Unloading (`R02` → `C01/C02/C03`).*

#### 1. Primary Circulation Pumps (`PUMP 1 / 2 / 3` — Continuous Duty)
- **Key Gauges (Mind the Multipliers!):**
  - `CORE INLET` (`0–550 °C`): Flow-weighted temperature of coolant returning from active Steam Generators.
  - `MODERATION LEVEL` (`0–100%`): Effective neutron moderation in the core. Drops sharply if core water level falls or begins boiling.
  - `CORE VESSEL`: Scale reads `0–2500 × 100` = **250,000 L (250 kL)**.
  - `OVERALL`: Total primary circuit fill percentage (`0–100%`, green ≥80%).
- **Controls & Maintenance:** Master `PRIMARY PUMP SPEED` (`ORDERED` / `CURRENT`, `SLOW`/`MEDIUM`/`FAST`, `START`/`STOP` `01–03`) plus individual `01/02/03` speed dials.
  - Circulation pumps **consume lubricating oil** while running—low oil pressure causes rapid damage! Watch the `CIRCULATION PUMPS` matrix for `DRY` (cavitation/no water) and `OVERLOAD` alarms.
  - **Pipe Flow Cap Tip:** Primary loop pipes cap flow (e.g., 1,200 L/min per upgraded loop). Running pumps faster than the pipe cap gives zero extra cooling while burning extra power and accelerating wear (and pushing >50% primary speed on standard setups can add unnecessary wear/burnup).

#### 2. Freight (Charging) Pumps & The Water Supply Chain (Intermittent Duty)
Unlike circulation pumps, **Freight / Charging Pumps** are one-way transfer pumps designed for **intermittent filling**—they do **not** circulate coolant, do **not** auto-shutoff when a tank fills, and do **not** consume oil.

Follow the exact **3-stage water chain** on the `Charging system` screen:
1. **Stage 1 — External Intake (`R00 PUMP` / `EXTERNAL FREIGHT PUMP`):** Draws unlimited raw water from the outdoor source into the **500 kL External Coolant Reservoir** (`EXTERNAL RESERVOIR`, `L 500 × 1000`).
2. **Stage 2 — Distribution to Storage Tanks (`R01 PUMP` / `INTERNAL FREIGHT PUMP`):** Pumps water from the 500 kL Reservoir through the **Tunnel** and splits it via **three physical manual valves** (no remote control in the Control Room—check their live `OPEN`/`CLOSE` indicator lights on the Freight Pump Console!):
   - **`M01 Valve`** *(Chemical Treatment Room, upper level L2)* → **Water Tank (80 kL)** for chemical system rinsing.
   - **`M02 Valve`** *(Reactor Core Containment Room L0, stairs right of Primary Tank)* → **Core Pool Storage Tank (`EXTERNAL TANK`, 80 kL)**.
   - **`M03 Valve`** *(Reactor Core Containment Room L0, just behind `M02`)* → **Primary Circuit Storage Tank (`INTERNAL TANK`, 150 kL)**.
   - **Correct Loading Protocol** *(note: the Freight Console's white label has an in-game typo saying "M02 closed and M02 open"; follow the Charging desk card instead)*:
     - *Fill Chemical Water Tank:* Open **only `M01`**.
     - *Fill Core Pool Tank:* Close **`M01` & `M03`**, open **only `M02`**.
     - *Fill Primary Storage Tank:* Close **`M01` & `M02`**, open **only `M03`**.
3. **Stage 3 — Tank-to-Circuit Charging (Freight Pump Console):**
   - **`CORE POOL PUMP`** (`LOAD` / `OFF` / `REMOVE` rotary): Moves water between the 80 kL Core Pool Storage Tank and the 150 kL **Core Outer Vessel (Core Pool)**. Keep Core Pool at **100%** during operation for radiation shielding; drain to **≤50%** before opening fuel hatches.
   - **`PRIMARY CIRCUIT PUMP`** (`LOAD` / `STOP`): Injects makeup water from the 150 kL Primary Storage Tank into the Reactor Core (works only when primary loop has free space and pressure allows).
   - **`SECONDARY CIRCUIT PUMP`** (`LOAD` / `STOP`): Fills the **Condenser** from the cooling tower basin (never leave running unattended or you'll flood the condenser!).

*(For the lower-left **Truck Unloading `R02` / `C01–C03`** section of the Charging System panel, see Section 10.)*

### Operator Intuition & Common Pitfalls
- **Pre-Stage Your Tanks Before Emergencies:** Always keep the `EXTERNAL RESERVOIR` (500 kL) and `INTERNAL TANK` (150 kL) topped off! Discovering that `M03` is shut while your primary loop is losing coolant wastes precious minutes sprinting into containment.
- **Give `R00`/`R01` a Head Start When Cold-Filling:** If filling an empty plant from scratch, fill the storage tank *before* starting the Core Pool Pump or Primary Charging Pump so you don't run downstream charging pumps dry.
- **Don't Swim in the Core Pool:** Climbing down ladders underwater into a flooded Core Pool causes drowning damage!

> ### Real-World Comparison: Reactor Coolant Pumps & CVCS
> - **Constant-Speed Giant RCPs:** Real PWR Reactor Coolant Pumps are colossal vertical centrifugal pumps (each drawing **5–7 MW of electricity** and moving ~300,000–400,000 L/min!) that run at **fixed full speed** whenever the plant operates. Real operators never throttle RCP speed to adjust reactor power—the primary loop carries full mass flow constantly, and faster flow strictly *improves* turbulent convective heat transfer and safety margins.
> - **Emergency Core Cooling (ECCS):** Real PWRs back up their normal charging pumps with dedicated high-pressure safety injection (HPSI) pumps, passive nitrogen-pressurized accumulators, and giant Refueling Water Storage Tanks (RWSTs holding >1,500,000 L of borated water) that automatically flood the core within seconds of a pipe break.


---

## 7. Steam Generators, Secondary Mass Balance & Drain System

### The Physics: Phase Change, Latent Heat & The Mass-Energy Balance
The **Steam Generator** (also labeled *Evaporator* in some menus) is the heat bridge between the radioactive primary loop and the clean steam-power loop. Inside its towering steel shell sit thousands of thin, inverted **U-tubes**:
- **Inside the tubes:** Pressurized **160 bar** liquid primary water enters at ~330–350 °C (`IN`), gives up heat through the tube walls, and exits cooler (`OUT`) back toward the reactor core.
- **Outside the tubes:** Lower-pressure (**~60 bar**) secondary water submerges the U-tube bundle. Because water boils at **~276 °C at 60 bar**, the incoming primary heat vigorously boils the secondary water into high-pressure dry steam (**latent heat of vaporization**), which rises through moisture separators at the top and rushes down the steam line to the turbines.

Keeping a Steam Generator happy comes down to **two simultaneous conservation laws**—visualized directly by the **3-bar `BALANCE` gauge**:
1. **Mass (Liquid) Balance:** Liquid water entering via the Secondary Feedwater Pump (`RETURN FLOW`) must equal the water boiling away (`EVAPORATION RATE`).
   - If `RETURN FLOW` < `EVAPORATION RATE` → SG water level **drops** (risk of boiling dry, exposing the U-tubes, and losing core cooling!).
   - If `RETURN FLOW` > `EVAPORATION RATE` → SG water level **rises** (risk of flooding the steam dome and sending destructive liquid slugs into the turbines!).
2. **Energy (Steam) Balance:** Steam being created (`EVAPORATION RATE`) must equal steam leaving toward the turbine/bypass (`STEAM OUTLET`).
   - If `EVAPORATION RATE` > `STEAM OUTLET` → Steam accumulates in the dome → **SG pressure climbs**.
   - If `STEAM OUTLET` > `EVAPORATION RATE` → Steam drains faster than it boils → **SG pressure falls**.

![Steam Generator and Condenser Mass-Energy Balance Cheat Sheet](Nucleares_Balance.jpg)
*Steam Generator & Condenser Balance diagram: trace how `Return Flow`, `Evaporation Rate`, and `Steam Outlet` govern SG Coolant Volume & Pressure on the left, while `Extraction Flow`, `Evaporation`, and `Condensate Flow Rate` govern Condenser Fill Level on the right.*

### Control Room Panels: Steam Generator & Drain System

![Steam Generator Control Panel](manual_images/panel_steam_generator.jpg)
*Control Room — Steam Generator panel: Status (`01–03`), Primary `IN`/`OUT` & main SG Temperature, Pressure, Coolant Volume (`600 × 100 = 60 kL`), 3-bar `BALANCE` display, digital `STEAM OUT`, Pressure Relief Vents, Secondary Pump Speed, and Main Steam Control Valves (MSCV).*

![Drain System & Vents Panel](manual_images/panel_drain_system.jpg)
*Control Room — Drain System & Vents panel: Emergency `VENT CORE VALVE 01`, `TURBINE A/B/C VENTS`, Steam Generator Drain Valves (`DV01–DV03`), and `CONDENSER DRAIN VALVE`.*

#### Reading the Steam Generator Controls
- **Per-Generator Instruments (`01` = SG A, `02` = SG B, `03` = SG C):**
  - `TEMPERATURE`: Main SG temperature (`0–800 °C`, green ~240–520 °C), flanked by primary hot-leg **`IN`** and cold-leg **`OUT`** sub-gauges. A healthy `IN → OUT` temperature drop confirms vigorous heat transfer; if `IN ≈ OUT`, either the SG boiled dry or steam isn't leaving!
  - `PRESSURE`: `0–120 bar` (green ~35–85 bar, target **~60 bar**). The **High-Pressure Alarm sounds at 100 bar**. **CRITICAL:** Steam Generators in *Nucleares* have **NO automatic safety relief valves**—if you don't open `MSCV`, `TURBINE BYPASS`, or `PRESSURE RELIEF VENTS`, overpressure will rupture vessel integrity!
  - `COOLANT VOLUME`: Scale reads `0–600 × 100` = **60,000 L (60 kL)** (green ~18–42 kL, center 30 kL). The level status light turns red strictly in the red zones (**<25%** or **>75%**).
  - **`BALANCE` (3-Column Bar Graph):** Default scale starts at **75 kg/min**, with **`+`/`-` buttons** at the top to adjust vertical zoom manually.
  - **`STEAM OUT` & `MAIN STEAM CONTROL VALVES` (MSCV, `01–03` + `LINK`):**
    - Base steam pipe capacity is **`50 kg/min` at 100% MSCV** (**nominal flow around ~66% open**). Installing both levels of the **EVAPORATOR** upgrade (+10% each) raises capacity up to **~60 kg/min**.
    - Remember: `MSCV` throttles steam into the **Turbine**, while **`TURBINE BYPASS`** (on the Generation panel) routes steam around the turbine straight to the Condenser.
  - **`SECONDARY PUMP SPEED`:** Controls Secondary Circulation Pumps (`A2/B2/C2`, linear flow vs. % speed; consume oil while running) returning **liquid condensate from the Condenser back into each Steam Generator**.
  - **`PRESSURE RELIEF VENTS` (`01/02/03`):** Manual emergency relief switches that vent **steam only** (they are located at the top of the steam generator) directly to atmosphere (fast relief for steam overpressure when `MSCV`/`BYPASS` aren't enough, at the cost of losing secondary water inventory).
- **Drain System & Vents Panel (`DV01–DV03` & `CONDENSER DRAIN`):**
  - `STEAM GENERATOR 1/2/3 DRAIN VALVE` (`DV01/DV02/DV03`): **Bottom** drain valves that dump **liquid water** (not steam—see `PRESSURE RELIEF VENTS` above) out of a flooded or liquid-locked SG—or during fast shutdown cooldowns—into the front-of-building *Steam Generator Evaporator Pool* (looks like a large brick well).
  - `CONDENSER DRAIN VALVE`: Drains excess liquid water from an overfilled Condenser.
  - **`VENT CORE VALVE 01` (Red):** Emergency **primary steam/vapor vent** (shown as `Vent %` atop the Core on the Primary Circuit mimic, lighting `VENT VALVE` on the Reactor Core desk when open). Vents steam and steam overpressure out of the core during primary-boiling or meltdown emergencies (when **`STEAM LEVEL`** on the Reactor Core desk and **`STEAM DETECTED` / `HIGH STEAM LEVEL`** on the overhead annunciator board light up). It does **not** drain liquid water from the Core Vessel—use **`RCV`** on the **Loop Overview panel** for draining coolant. During normal subcooled operation, opening it has no effect.
  - **`TURBINE A/B/C VENT`:** Emergency turbine steam vents (capable of stopping a turbine when opened fully). *(Keep all drains & vents at `000%` and switches returned to `OFF` during normal ops!)*

### Operator Intuition & Common Pitfalls
- **Read `BALANCE` in One Second:**
  - `RETURN FLOW` < `EVAPORATION RATE` → SG water level falling → raise `SECONDARY PUMP SPEED` (or drop SG pressure if pressure is blocking return flow).
  - `EVAPORATION RATE` > `STEAM OUTLET` → SG pressure climbing → open `MSCV` / `BYPASS` slightly or lower core power/primary flow.
  - `STEAM OUTLET` > `EVAPORATION RATE` → SG pressure falling → close `MSCV` slightly or raise core power/primary flow.
- **The Liquid-Locked Overpressure Trap:** If SG pressure climbs so high that water's boiling point ($T_\text{sat}$) exceeds the SG water temperature, **boiling stops completely** (just like inside the primary loop!). Because `MSCV`, `TURBINE BYPASS`, and `PRESSURE RELIEF VENTS` all sit at the **top** and pass **steam only**—not liquid water—opening them won't relieve a liquid-locked SG! Rescue it by briefly opening the **bottom** **`DV01/DV02/DV03` (Steam Generator Drain Valve)** on the Drain System panel while reducing primary heat.
- **Ambient Weather Heat Loss:** When weather effects are enabled, Steam Generators continuously lose a small amount of heat to outdoor air—expect slightly more condensation inside the SG during frigid winter weather!

> ### Real-World Comparison: Giant Vertical U-Tube Steam Generators
> ![PWR Steam Generator U-Tube Bundle](manual_images/steam_generator.jpg)
> *Looking down inside a real Combustion Engineering PWR steam generator at its dense U-tube bundle—up to 10,000+ corrosion-resistant Inconel alloy tubes transferring ~1,000 MWth of heat per vessel! (Source: US NRC / Wikimedia Commons)*
>
> - **Automatic Safety Protection:** Real PWR steam generators are fitted with banks of spring-loaded **Main Steam Safety Valves (MSSVs)** that pop open automatically at set pressures without needing electricity or operator input, backed up by operator-controlled atmospheric dump valves (PORVs).
> - **Shrink and Swell:** Real SG level control is notoriously tricky during rapid load swings because opening the turbine throttle drops SG pressure, causing underwater steam bubbles to expand ("swell") and briefly push the water level gauge *up* even though liquid mass is leaving—the exact opposite of intuition!

---

## 8. The Condenser, Vacuum Physics & Steam Jet Air Ejectors

### The Physics: Why Vacuum Supercharges Every Steam Power Plant
Why spend power pulling a **90% vacuum (`≤0.1 bar`)** inside the Condenser? Why not just let exhaust steam vent out at normal atmospheric pressure (`1.0 bar`)?

Two laws of thermodynamics explain why the Condenser is the secret engine of every thermal power station on Earth:
1. **Huge Pressure Drop = Huge Turbine Work:** A steam turbine extracts mechanical work from the pressure and enthalpy drop across its blades. Exhausting into **0.1 bar** instead of **1.0 bar** lets steam expand to roughly **10× greater volume**, squeezing dramatically more torque out of every single kilogram of steam!
2. **Carnot Efficiency & Low-Temperature Condensation:** Under the Second Law of Thermodynamics, maximum theoretical cycle efficiency is $\eta_\text{Carnot} = 1 - T_\text{cold} / T_\text{hot}$ (in Kelvin). At 1.0 bar, steam cannot condense below 100 °C (373 K); at **0.1 bar**, steam condenses cleanly at **~45 °C (318 K)**—turning billowing low-pressure steam back into compact liquid water (which shrinks in volume by >1,000×, passively helping sustain the vacuum!) so feedwater pumps can return it to the Steam Generators using minimal energy.

**Why doesn't the vacuum stay perfect forever?** Tiny air leaks and dissolved non-condensable gases slowly seep into the sub-atmospheric condenser shell. Unlike steam, air **cannot condense** on cold water tubes—if left unremoved, it blankets the cooling tubes, wrecks heat transfer, raises condenser pressure, and kills turbine torque!

**How a Steam Jet Air Ejector (SJAE) Pulls Vacuum With Zero Moving Parts:**
Using the **Venturi effect**, a small stream of high-pressure **motive steam** accelerates to supersonic speed through a converging-diverging nozzle. That fast jet creates a deep low-pressure zone that entrains (sucks) non-condensable gases and vapors out of the Condenser and discharges them into the **Vacuum Retention Tank (40 kL)**, where the motive steam condenses back into reusable water while gases vent away. Because the ejector needs live steam flow to run, an **Electric Vacuum Pump** assists during cold startup and low-power ops until enough steam flows to run the ejector self-sufficiently!

![Secondary Loop, Turbines, Condenser & Steam Jet Ejector Plumbing Diagram](manual_images/diagram_secondary_ejector.png)
*Zoomed secondary-side schematic from `full_diagram.png`: trace how `Startup Motive Steam Inlet` (yellow dashed) taps off the **Turbine Bypass** headers, `Operational Motive Steam Inlet` taps off the **Turbines**, the **Steam Jet Ejector** sucks through `Condenser Suction` into the **40 kL Vacuum Retention Tank**, and water returns either via the **Vacuum Pump** (during startup) or via **`Condensate Return`** (once the pump is turned OFF).*

### Control Room Panel: Condenser & Steam Jet Ejector

![Condenser & Steam Jet Ejector Control Panel](manual_images/panel_condenser_ejector.jpg)
*Control Room — Condenser & Steam Jet Ejector panel: Cooling/Circulation pump matrix, Fill Level (`3600 × 100 = 360 kL`), 3-bar Condenser Balance graph, Temp / Pressure / Vacuum gauges, live Steam Jet Ejector schematic, Retention Tank mini-gauges, Cooling Pump Speed, Electric Vacuum Pump, and 3 Ejector Valve dials.*

#### Panel Instruments, Valves & Exact Operation
- **Condenser Core Gauges:**
  - `FILL LEVEL`: `0–3600 × 100` = **360,000 L (360 kL)**. Watch the 3-bar **Condenser Balance** chart right beside it: match **`EXTRACTION FLOW`** (left — water pumped out by Secondary Pumps) to **`CONDENSATE FLOW RATE`** (right — steam condensing into liquid), keeping `EVAPORATION` (center) at **0**!
  - `TEMP` (`0–100 °C`), `PRESSURE` (`0–1.0 bar`, **target ≤0.1 bar**), and `VACUUM` (`0–100%`, **target high green ≥90%**).
  - **`COOLING PUMP SPEED` (`D1 Pump`):** Pumps cold water from the Cooling Tower basin through the Condenser's cooling tubes. Too low → condenser heats up, pressure climbs, condensation stalls; too high → wastes auxiliary power and overcools condensate returning to the SGs. *(Outdoor climate & seasons directly affect cooling water temperature.)*
- **Retention Tank Mini-Gauges:**
  - `RETENTION TANK LEVEL` (`0–100%`): Keep in the healthy middle band (~30%–70%). **Too dry** → starves and damages the Electric Vacuum Pump (triggers `Condenser Retention Tank Low Volume` alarm); **too full** → floods the tank and causes vacuum collapse!
  - `STEAM JET EJECTOR MOTIVE FLOW RATE` (`0–100%`): Indicates steam driving the ejector during ejector-only mode.
  - `RETENTION TANK PRESSURE` (`0–10 bar`): Keep in green; high pressure creates backpressure blocking ejector discharge.
- **The Vacuum Train — Electric Pump & 6 Valves:**
  1. **`ELECTRIC VACUUM PUMP`:** `ON`/`OFF` + **`STARTUP MODE`** (double suction power; rapidly drains Retention Tank to establish initial vacuum) vs. **`OPERATIONAL MODE`** (gentle maintenance mode for low steam flows).
  2. **`STARTUP MOTIVE STEAM INLET` (`SMSI`, Console Dial):** Draws motive steam from the **Turbine Bypass** lines into the ejector → fills Retention Tank.
  3. **`OPERATIONAL MOTIVE STEAM INLET` (`OMSI`, Console Dial):** Draws motive steam from the **Turbines** into the ejector → fills Retention Tank.
  4. **`CONDENSATE RETURN VALVE` (Console Dial):** Routes condensed motive steam from the Retention Tank back to the Condenser so Retention Tank level holds steady.
     - **CRITICAL RULE:** Keep **`CONDENSATE RETURN VALVE` at `000%` (CLOSED)** whenever the Electric Vacuum Pump is running—opening it while the pump runs lets liquid water flood the pump!
  5. **`Condenser Suction` & `Vacuum Pump Suction` (Diagram Valves, `100%` normally):** Connect the Condenser → Ejector → Retention Tank → Vacuum Pump.
  6. **`Retention Tank Vent` (Manual Local Valve, `0%` normally):** Emergency physical vent on the 40 kL Retention Tank in Condenser Room L0 to bleed non-condensable gas if `RETENTION TANK PRESSURE` spikes.

### Operator Intuition & Common Pitfalls
- **How Retention Tank Level Actually Moves:** Think of it as a simple bathtub:
  - **Inflow (fills tank):** Motive steam through **`SMSI`** (from Bypass) and **`OMSI`** (from Turbines).
  - **Outflow (drains tank):** The **`ELECTRIC VACUUM PUMP`** (`STARTUP MODE` drains fast; `OPERATIONAL MODE` drains moderately).
  - If Retention Tank is **dropping** while the vacuum pump runs → open `SMSI`/`OMSI` more (or switch pump from `STARTUP` to `OPERATIONAL` mode). If **rising** → dial `SMSI`/`OMSI` down slightly (or pulse `STARTUP MODE` briefly).
- **Switching to Self-Sustaining Ejector-Only Mode (Zero Vacuum-Pump Power!):**
  - Once steady turbine steam flow exceeds **~5 kg/min** (more comfortably ≥10–20 kg/min for strong margin) and the Retention Tank sits nicely in the middle green band:
    1. Turn **`ELECTRIC VACUUM PUMP` OFF**.
    2. Open **`CONDENSATE RETURN VALVE`** (even `1%–5%`—or higher—routes condensate back and pins Retention Tank level steady).
    3. Open **`OMSI`** (and **`SMSI`** if you're using Bypass) high (e.g., `70%–100%`) and verify `VACUUM` holds solid! *(Note: you will always lose a tiny dip of vacuum right during handoff before it stabilizes; if vacuum keeps falling, re-enable the Electric Vacuum Pump in `OPERATIONAL MODE` and close `CONDENSATE RETURN` back to `000%`!)*
- **The #1 Silent Killer — Ejector & Pump Wear:** Watch AO's maintenance report closely! **Above 50% wear**, the Steam Jet Ejector and Vacuum Pump rapidly lose integrity and can suddenly drop vacuum—which instantly begins destroying spinning turbines! Service vacuum hardware **before 50% wear** and Cooling Pump `D1` **before 70% wear**.

> ### Real-World Comparison: Cooling Towers & Evaporative Cooling
> ![Nuclear Power Plant Cooling Towers](manual_images/cooling_towers.jpg)
> *Hyperbolic natural-draft cooling towers at the Vogtle Nuclear Generating Station (Georgia, USA). The iconic white plume rising from the top is 100% clean water vapor—radioactive primary water is two isolated heat exchangers away! (Source: Wikimedia Commons)*
>
> - **Why Hyperbolic Cooling Towers Have That Shape:** That graceful hourglass curve isn't just structural strength—it accelerates rising warm humid air via the **chimney (stack) effect**, pulling cool ambient air in around the open bottom rim without needing giant fans! Warm condenser cooling water (~35–40 °C) sprays over fill packing inside the base; ~1–2% evaporates into the rising updraft, chilling the remaining 98% back down to ~25 °C by absorbing huge latent heat of vaporization.
> - **Real Condenser Vacuums:** Commercial PWR condensers operate around **0.05–0.08 bar absolute** (~33–41 °C), using multi-stage Steam Jet Air Ejectors or liquid-ring vacuum pumps paired with **Circulating Water Pumps (CWPs)** pumping over 1,000,000 L/min of cooling water!

---

## 9. Steam Turbines, Synchronous Grid Connection, Resistors & Transformers

### The Physics: Converting Spinning Steam Into Grid-Locked AC Electricity
High-pressure steam blasts across rows of precision-curved airfoil blades inside the **Steam Turbine**, expanding and pushing the central steel rotor with immense **mechanical torque**. That spinning shaft drives the **Main Electrical Generator**:
- **Electromagnetic Induction (Voltage):** A DC current called **Field Excitation** magnetizes the spinning rotor into a giant rotating electromagnet. As its magnetic poles sweep past stationary copper coils (**stator windings**), Faraday's Law induces a clean sinusoidal **Alternating Current (AC) voltage** (`V`). Turning Field Excitation up raises generator voltage; turning it down lowers voltage.
- **Grid Frequency (50 Hz / 60 Hz) & Phase Matching:** Every power plant plugged into a regional grid is electromagnetically locked together like teeth on a continental gear! In a **50 Hz** grid, AC voltage reverses direction 50 times every second.
- **Why You MUST Synchronize Before Closing the Circuit Breaker:** Closing a breaker connects your generator's spinning sine wave directly to the colossal power grid's sine wave. Three conditions must match tightly:
  1. **Same Voltage (`V`):** If your generator voltage is too low, grid power surges *backward* into your generator ("motoring" it!).
  2. **Same Frequency (`Hz` / `RPM`):** Your shaft must spin at matching grid frequency.
  3. **Same Phase Angle (`0°` — 12 o'clock on the Synchroscope):** Closing the breaker **180° out of phase** slams opposing voltage peaks together—effectively a dead short circuit that hammers the generator shaft with violent electromagnetic shock torque capable of shearing couplings and destroying transformers!
- **Step-Up Transformers:** Generators output medium-high voltage (in-game **22,000 V / 22 kV**) to keep stator insulation manageable, while long-distance transmission lines run at **220 kV** (or 345–500 kV in real life) because raising voltage 10× cuts transmission current 10× and slashes resistive line heating losses ($P_\text{loss} = I^2 R$) by **100×**!

### Control Room Panel: Generation & Distribution

![Generation & Distribution Control Panel](manual_images/panel_generation_distribution.jpg)
*Control Room — Generation & Distribution panel: Generated Power/Level, Turbine Pressure/Temp/Torque, Electric Generation (`GEN 01–03` vs `GRID`), Resistor Bank & Transformer monitors, Turbine Bypass Valves, Turbine Trip, Synchroscope (`TURBINE SELECTOR`), Resistor Switches/Bypass, and Torque Stabilizer.*

![Live Generation & Grid Synchronization Example](manual_images/panel_generation_live_sync.jpg)
*Live running example (`GEN 03` generating **41 MW** at **3060 RPM**, **50.0 Hz**, **20,377 V**, **2,056.4 A** against `GRID` **36 MW / 22,000 V / 50.0 Hz**). Notice the `TRANSFORMERS` column reading `00000`—a classic mistake showing why you must verify your active transformer is connected in the Distribution Hall!*

#### Panel Instruments & Controls
- **Turbine Monitors (`01` / `02` / `03` = High-Pressure Turbines):**
  - Watch `PRESSURE`, `TEMPERATURE`, and **`TORQUE`** (nominal torque reference = **33**).
  - **Torque Limits:** Minimum torque to stay synchronized is **~2.0–2.8** (roughly **~8–9 MW** floor per turbine; below this the turbine stalls and desyncs!). Above **100% torque**, turbines wear proportionally faster; above **110%**, `TURBINE OVERLOAD` alarms (scaling with turbine power upgrades).
- **Electric Generation Matrix (`GEN 01–03` vs. `GRID`):**
  - Displays live `kW/MW`, `RPM`, `V`, `Hz`, and stator load current `A` (auto-switching to `kA` above 9,999.9 A; follows $I = P / V$, reading `0` while breaker is open).
  - Check the small indicator LEDs below each column: **`MINIMUM TORQUE REACHED`**, **`STABLE RPM`**, `CIRCUIT BREAKER CLOSE`, and `SYNC`.
  - **Generator Overload Alarm:** Sounds above **110% of rated generator capacity**.
- **`TURBINE BYPASS VALVES` (`01–03` + `LINK`):** Divert SG steam directly into the Condenser around the turbines (capped at `opening × bypass line capacity` so MSCVs keep control). Useful during startup warmup or emergency steam dumping—during steady power ops, prefer controlling reactor heat & MSCV rather than wasting steam through bypass.
- **`TORQUE STABILIZER` (`ON`/`OFF`):** Dampens generator power jitter. Engage **only once inside normal operating range** (Easy/Normal: aggressive ±4% hold; Advanced: smooth damping without artificial lock).
- **`TURBINE TRIP` (Guarded Red Button):** Instantly dumps turbine steam to the emergency condenser and trips the breaker open.

#### Step-by-Step Grid Synchronization (Synchroscope)
1. Confirm **Condenser Vacuum is established** (`≤0.1 bar`) and **at least one Transformer is connected** (check `CONNECTED TRANSFORMERS` lights!).
2. Choose the active turbine on **`TURBINE SELECTOR` (`01` / `02` / `03`)** beneath the Synchroscope.
3. Wait for `MINIMUM TORQUE REACHED`, `STABLE RPM`, `GEN`, and `GRID` lights to illuminate.
4. Match **Voltage (`V`)** to the `GRID` column (`~22,000 V`) using **`FIELD EXCITATION VOLTAGE RAISE / LOWER`**.
5. Match **Shaft Speed & Frequency (`50.0 Hz`)** to **`3060 RPM`** (note `MAX: 3060 RPM` LED above the synchroscope; running above 3060 RPM risks electrical overload!) using **`GENERATOR RPM RAISE / LOWER`** (and fine MSCV trims).
   - Synchroscope ring spins **counter-clockwise (left)** = `TOO SLOW` (<3060 RPM) | **clockwise (right)** = `TOO FAST` (>3060 RPM).
6. When the LED drifts slowly past or holds steady at **12 o'clock (`0`)** and **`SYNC`** lights green → hit **`CIRCUIT BREAKER CLOSE`**! *(Closing out of sync damages generators and transformers on Normal/Advanced!)*

#### Power Routing: Resistor Banks & Step-Up Transformers
Power flows strictly in sequence: **`1. Electric Generation` → `2. Resistor Banks (surplus dump)` → `3. Transformers → City Grid`**.
- **Resistor Banks (`01–04`):** Each bank holds 4 replaceable resistor blocks (25% capacity each). Arm banks via `RESISTOR BANK SWITCHES` (`01–04` + green **`MAIN`**).
  - **`RESISTOR BYPASS`:** `AUTO BYPASS ON` automatically shunts every kW above `DIVERT SURPLUS FROM` (city demand) into the resistor banks; `OFF` allows manual `%` diversion (`25%` / `50%` / `100%` presets). *(Note: Flipping the physical `BYPASS` lever down in the Transformer Room disables Control Room control!)*
  - **Thermal Limits & Upgrades:** Sustained dumping heats resistor blocks (`TEMPERATURE 01–04`, `RESISTANCE BANK OVERHEATED` alarm) and burns them out (must take bank offline to replace blocks manually, unless AO has the *Maintain Resistor Banks* upgrade). Switched-off/unloaded banks cool down automatically. The `Increase Absorption` upgrade adds +10%/level (a fully upgraded Class A bank rises from **90 MW → 135 MW**).
- **Transformers (`01–03`):** Monitor `MAXIMUM CAPACITY`, `POWER DELIVERED`, `VOLTAGE` (`220 kV` at nominal speed), `DEMAND EXCEEDED` (>110% demand, stronger >150%), and `DISCONNECTED FROM POWER GRID`.
  - **Overload & Wear Rules:** Running a transformer **above 120% load damages integrity** (raisable via the 4-level `Overload Protection` upgrade). Normal wear scales with load—running at 50% load doubles transformer maintenance life!
  - **No Transformer Trap:** If zero transformers are connected while turbines generate power, 100% of electricity dumps into the Resistor Banks—and any excess beyond bank capacity **immediately damages the turbines**!

### Operator Intuition & Common Pitfalls
- **Mastering Early-Game Low Demand (~10–20 MW):** Beginners often start the reactor way too hot (350 °C + high primary pump), flood the turbine with steam, and then burn out resistor banks trying to hit tiny 10–15 MW early demand. Instead, **run cooler (~250–290 °C)** with gentle primary flow (15%–25%), throttle `MSCV` low, keep just enough steam to hold `TORQUE > 3` and keep vacuum steady, and use Resistor `AUTO BYPASS` only briefly during transients!
- **Unstable Grid Event:** Once connected to the grid, your generator follows grid frequency automatically—don't panic-click RPM buttons! Focus strictly on adjusting **power output** up when grid frequency drops and down when frequency rises.
- **Check `TOTAL DEMAND = DAILY + EVENTUAL`:** Read the Main Status Screen (`panel_control_room_live.jpg`) regularly—`EVENTUAL` surges (heatwaves, neighboring plant trips) can double demand suddenly and drop right back down hours later.

> ### Real-World Comparison: Inside a Nuclear Turbine Hall
> ![Nuclear Power Plant Turbine Hall](manual_images/turbine_hall.jpg)
> *Turbine hall of the Donald C. Cook Nuclear Generating Station (Michigan, USA): Main Electrical Generator in the foreground, tandem High-Pressure (HP) and multi-stage Low-Pressure (LP) steam turbines down the centerline, and huge Moisture Separator Reheaters (MSRs) flanking the sides. (Source: US NRC / Wikimedia Commons)*
>
> - **Multi-Stage HP + LP Turbines & Reheat:** A real 1,000 MWe PWR doesn't use a single HP cylinder—it expands steam first through a compact **High-Pressure (HP) turbine**, dries and reheats the wet exhaust in **Moisture Separator Reheaters (MSRs)** (wet droplets traveling at supersonic speeds erode steel blades like sandblasters!), and then expands it through **two or three massive Low-Pressure (LP) turbines** whose last-stage blades exceed 1.3 meters long!
> - **Why `3060 RPM` Instead of `3000 RPM`?** Real commercial nuclear generators are **synchronous machines** spinning at exact grid frequency: **3000 RPM** (2-pole) or **1500 RPM** (4-pole) on 50 Hz grids (or 3600 / 1800 RPM on 60 Hz grids). *Nucleares*'s **3060 RPM** target actually mirrors a **2-pole asynchronous (induction) generator** spinning 2% faster than 3000 RPM synchronous speed ("negative slip")—paired in-game with a synchronous generator's synchroscope and field excitation controls.
> - **No Megawatt Resistor Banks in Real Plants:** Real nuclear plants never dump 100+ MW into giant air-cooled resistors—grid load rejections are handled by rapid **Condenser Steam Dump Valves** (bypassing steam directly to the condenser) combined with automatic rod insertion ("power runback").

---

## 10. Radiochemistry: Xenon-135 Poisoning, Boric Acid Shim & Truck Logistics

### The Physics: Fission-Product Poisons & Soluble Chemical Shim
If you hold your control rods completely still for 12 hours, why does reactor power mysteriously sag—and why can't you restart a reactor immediately after shutting down from high power on *Advanced* difficulty? Welcome to the most famous phenomenon in nuclear reactor physics: **Xenon-135 Poisoning**.

#### 1. The Iodine-135 → Xenon-135 Decay Chain ("The Iodine Pit")
When $^{235}\text{U}$ splits, one of its most common fission chains produces radioactive **Iodine-135** (which absorbs almost no neutrons). Over hours, $^{135}\text{I}$ beta-decays into **Xenon-135**, which in turn decays into harmless **Cesium-135**:

$$
{}^{235}\text{U} + n \longrightarrow \dots \longrightarrow {}^{135}\text{I} \;\xrightarrow{\;t_{1/2} = 6.57\text{ h}\;}\; {}^{135}\text{Xe} \;\xrightarrow{\;t_{1/2} = 9.14\text{ h}\;}\; {}^{135}\text{Cs}
$$

**Why $^{135}\text{Xe}$ is a monster:** Xenon-135 has the largest thermal neutron absorption cross-section of any known isotope—roughly **2.6 million barns** (hundreds of times greedier than boron or cadmium!). Every $^{135}\text{Xe}$ atom acts like a microscopic black hole soaking up neutrons and choking the chain reaction.

Xenon disappears in **two ways**: (a) natural radioactive decay ($t_{1/2} = 9.14\text{ h}$), and (b) **"Xenon Burnout"** (absorbing a neutron converts $^{135}\text{Xe}$ into harmless $^{136}\text{Xe}$—so high reactor power actively *burns away* Xenon!). That tug-of-war creates **counterintuitive transients** whenever you change power:
- **Power Increase:** Higher neutron flux immediately **burns off** existing $^{135}\text{Xe}$ → Xenon *dips* temporarily (boosting reactivity even further!) before fresh $^{135}\text{I}$ decays hours later and lifts Xenon to a higher steady equilibrium.
- **Power Decrease / Shutdown ("The Iodine Pit"):** Dropping power cuts Xenon burnout instantly, yet all the $^{135}\text{I}$ already sitting in the fuel keeps decaying into $^{135}\text{Xe}$ with a 6.57-hour half-life! Xenon skyrockets, peaking around **~6–10 hours after shutdown** before finally decaying away by **~15–40 hours**. On *Advanced* difficulty, if Xenon peaks deeply enough, even pulling rods wide open may not overcome the poison until it decays!

#### 2. Boric Acid ("Chemical Shim"), Ion Exchange & Coolant pH
Why use dissolved **Boric Acid ($\text{H}_3\text{BO}_3$)** when you already have 72 control rods?
- **Uniform Flux Control:** Control rods push down locally at the top of the core, skewing the neutron flux and causing uneven fuel burnup and hot spots. Dissolved $^{10}\text{B}$ distributes **perfectly evenly throughout every millimeter of primary water**, allowing real PWRs to park control rods almost fully withdrawn and smoothly compensate for slow fuel burnup and Xenon swings by adjusting boron concentration (**ppm**).
- **Removing Boron via Ion Exchange:** Adding boron ("borating") is easy—just inject boric acid concentrate. Removing boron ("diluting") sends a sidestream of primary water through an **Ion-Exchange Resin Column** that chemically traps borate ions without draining primary water volume. Once the resin saturates, operators regenerate its capacity using **Sodium Hydroxide ($\text{NaOH}$)**.
- **Alkaline pH & Corrosion Prevention:** In real PWRs, hot acidic water aggressively corrodes steel pipes, seizing valves and fouling heat exchangers, so operators keep primary coolant mildly alkaline to form a protective oxide layer. *(In *Nucleares*, pH is **not** something you have to actively manage during normal operation—it is only a concern if you accidentally pump the wrong chemical into the wrong pipes; see Playbook 4 below.)*

### Plumbing & Control Systems: Where Everything Lives

Day-to-day chemistry operations (**boron dosing** and **boron filtration**) are run directly from the **Control Room** (`CHEMICAL TREATMENT` console). Adding boron requires **no valves at all**, and once the Ion Exchange loop valves are open, you can start or stop boron filtration right from your Control Room desk. You only need to leave the Control Room for **periodic maintenance and tank-refilling tasks**—regenerating a saturated Ion Exchange Column with NaOH (or checking pump fuses) in the **Chemical Treatment Room**, and setting the manual wall valves (`C01`/`C02`/`C03`) when refilling storage tanks from tanker trucks in the **Chemical Loading Room**. *(UI heads-up: the valve lights on the consoles are **read-only status indicators**, not clickable switches—the physical valves sit on the pipes in the Chemical Treatment and Loading rooms.)*

| Location | Role | Console / Equipment | What You Control Here |
| :--- | :--- | :--- | :--- |
| **1. Control Room** | **Standard Operations** | **`CHEMICAL TREATMENT`** console + overhead **`Chemical system`** mimic | • **Boric Acid Dosing** (`BORON PER MINUTE` — no valves needed)<br>• **Boron Filtration** (`ION EXCHANGE` filter pump)<br>• Remote **Truck Transfer Pump** (`R02`, after setting L2 wall valves)<br>*(Read-only valve status lights; no NaOH Cleaning Pump switch or Waste Tank dial—check overhead mimic for Waste %)* |
| **2. Chemical Treatment Room (L0–L2)** | **Periodic Maintenance & Column Cleaning** | **Local Chemistry & Freight Console** + physical tanks, pumps, Ion Column, manual valves & **wall fuse boxes** | • **`ION EXCHANGE CLEANING SYSTEM`** *(NaOH regeneration — ONLY here!)*<br>• Duplicate Dosing, Filtration & Freight Pump controls<br>• Physical manual valves (`ION EXCHANGE INLET/OUTLET`, `VALVE M01` Rinse fill, Rinse & NaOH outlets, tank `PURGE VALVE`s)<br>• Pump **wall fuse boxes** |
| **3. Chemical Loading Room (L2)** | **Tank Refilling (Trucks)** | **`CHEMICAL TRANSFER PANEL`** + **3 manual wall valves** directly to its left | • **Manual Truck Valves** (`C01` Boric Acid, `C02` NaOH, `C03` Diesel)<br>• **Transfer Pump (`R02`)** & `ENTRY GATE` |

![Chemical Treatment Room, Chemical Loading Room & Genset Plumbing](manual_images/diagram_chemical_loading.png)
*Complete chemical & fuel-delivery schematic from `full_diagram.png`: **Chemical Treatment Room L0–L2** (left — Boric Acid 100 kL, Cleaning/Rinse Water 80 kL filled via `M01`, NaOH 100 kL, Boric Acid Dosing Pump, Boron Filter Pump, Cleaning Pump, Ion Column, Chemical Waste 200 kL), **Chemical Loading Room L2** (right — `R02` External Chemical Pump + tanker truck → `C01` Boron / `C02` NaOH / `C03` Diesel reserves), and **Genset Room** (bottom right).*

---

#### Station 1: Control Room — `CHEMICAL TREATMENT` Console & Overhead Mimic

![Overhead Chemical System Live Mimic Monitor](manual_images/screen_chemical_mimic.jpg)
*Overhead **`Chemical system`** monitor above the Control Room chemistry console during live boron dosing (`Boron 49%`, `Dosing pump ON 30%`) — the quickest way to see every circuit at a glance: **Top:** `Boron` tank → `Dosing pump` → `Core` (no manual valve in the way!). **Bottom-left:** `NaOH` & `Water` tanks → manual valves → `Cleaning` pump → `Ion column` → `Waste` tank. **Right:** `Core` ↔ `Outlet`/`Return` manual valves ↔ `Filtering` pump ↔ `Ion column`.*

![Control Room Chemical Treatment Console](manual_images/panel_chemical_control_room.jpg)
*Control Room — **`CHEMICAL TREATMENT`** console during live operation (`BORON DOSING PUMP` green, `CURRENT: 015 g/M`, active `TOTAL BORON` and `DOSED BORON` strip charts, and `PRIMARY CIRCUIT pH` steady in the green band):*
- **Top-Left — 6 Read-Only Valve Status Lights** *(NOT clickable buttons!)*:
  - Row 1: **`ION EXCHANGE OUTLET`** & **`ION EXCHANGE INLET`** — status of the two manual green-pipe valves connecting the Core to the Ion Column (`Outlet` & `Return` on the overhead mimic).
  - Row 2: **`NaOH OUTLET VALVE`** *(feeds the Cleaning Pump from the NaOH tank)* & **`NaOH INLET VALVE`** *(`C02` truck fill valve in Chemical Loading Room L2)*.
  - Row 3: **`BORIC ACID INLET VALVE`** *(`C01` truck fill valve in Chemical Loading Room L2)* & **`M01 OUTLET VALVE`** *(confusing label: this is the **Water Tank Outlet Valve** feeding Rinse Water to the Cleaning Pump, NOT the `M01` fill valve!)*.
- **Middle-Left — `CHEMICAL PUMPS` Status Grid:** `BORON DOSING PUMP`, `BORON FILTER PUMP`, `CLEANING PUMP` (`white` = energized/standby; `DRY` = empty tank or closed valve; `OVERLOAD` = fault).
- **Center Charts & Gauges:** `TOTAL BORON` (`0–6,000 PPM`), `DOSED BORON` (`0–100 g/min`), `FILTERED BORON` (`0–20 PPM`); tank level dials (`SODIUM HYDROXIDE`, `RINSE WATER`, `BORIC ACID`); Core Boron (`PPM × 1000`); `CURRENT` dosing rate (`Max: 50 g/M` starter); `PRIMARY CIRCUIT pH` (green band **7–9**); `ABSORPTION CAPACITY` (Ion Column resin health `0–100%`); and a convenience **`REACTIVITY`** mirror (`COOL` / `CONSTANT` / `HEAT`).
- **Desk Controls (Left → Right):**
  1. **`TRANSFER PUMP` (`R02`):** Remote duplicate of the truck-unloading switches (`CONNECT TO FUEL TRUCK`, `RUN PUMP`). Handy *only after* you've already set the manual wall valves in Chemical Loading Room L2!
  2. **`BORON PER MINUTE` Keypad:** Type a rate (`1–50 g/M`) and press green **`SET`** to start dosing; type **`0`** + **`SET`** to stop.
  3. **Panel Activation Lever** *(silver/black lever with green LED)*: Powers this console ON/OFF.
  4. **`ION EXCHANGE`:** Controls the **Boron Filter Pump** (`START`/`STOP`, rotary dial, `SLOW`/`MEDIUM`/`FAST` presets, `CURRENT`/`ORDERED` readouts).

---

#### Station 2: Chemical Treatment Room (L0–L2) — Local Console, Manual Valves, Tanks & Fuses

![Chemical Treatment Room Console and Pump Fuse Box](manual_images/panel_chemical_room.jpg)
*Chemical Treatment Room — **Local Freight & Chemistry Console** (plus wall-mounted **`BORON FILTER PUMP`** fuse box on the far right):*
- **Left Half (Water Supply / Freight):** Live `Charging system` mimic screen, `EXTERNAL` / `INTERNAL RESERVOIR` gauges, `FREIGHT PUMPS` status, and `EXTERNAL WATER PUMP` / `INTERNAL WATER PUMP` switches (useful when refilling the 80 kL Rinse Tank via `VALVE M01`).
- **Right Half (Local Chemistry — Exclusive Controls!):**
  - **`ION EXCHANGE CLEANING SYSTEM`** *(leftmost desk block — **ONLY available in this room!**)*: Runs the **Cleaning Pump** (`START`/`STOP`, speed knob, `SLOW`/`MEDIUM`/`FAST`) to regenerate the Ion Column with NaOH.
  - **`WASTE TANK` Gauge & Bar** + **`ABSORBED BORON` Chart:** Tracks the 200 kL Chemical Waste tank (receives spent NaOH/rinse exhaust) and historical Ion Column absorption capacity (`%`).
  - **4 Valve Status Lights:** `ION EXCHANGE OUTLET`, `ION EXCHANGE INLET`, `NAOH OUTLET VALVE`, `M01 OUTLET VALVE`.
  - **Wall Fuse Boxes** *(right of the console, e.g., `BORON FILTER PUMP — SHOCK HAZARD PANEL FUSES`)*: **If a chemical pump shows ready/white yet refuses to pump, walk here and check its wall fuse box!**

![Manual Ion Exchange Inlet and Outlet Valves on Twin Green Pipes](manual_images/valves_ion_exchange.jpg)
*Chemical Treatment Room (L1) — Twin green primary-sidestream pipes with manual blue-handled valves signed **`ION EXCHANGE INLET`** (foreground) and **`ION EXCHANGE OUTLET`** (background). Open both to filter boron out of the primary loop; close both before cleaning the column with NaOH. (Shown as `Outlet` / `Return` on the overhead mimic screen.)*

![Ion Exchange Column in Chemical Treatment Room](manual_images/chem_ion_column.jpg)
*Chemical Treatment Room (L1) — The tall black **Ion Exchange Column** itself, connected to the green filtration loop at top and bottom. (Visible top-left: the L2 catwalk holding the chemical tanks and their white/orange purge lines.)*

![L2 Rinse Tank and NaOH Tank with Four Manual Valves](manual_images/chem_rinse_naoh_tanks.jpg)
*Chemical Treatment Room (L2 catwalk) — **`RINSE TANK`** (left, black, 80 kL) and **`NaOH TANK`** (right, white, 100 kL) with **4 manual valves** in one view:*
- **Top of black `RINSE TANK` (climb the black steps):** **`VALVE M01`** — inlet valve used to refill the Rinse Tank from Freight Pump `R01`.
- **Center T-junction going down through the floor to the Cleaning Pump:** Two unlabeled outlet valves face each other into the T-piece—**left (black pipe, blue handle down)** is the Rinse Tank outlet (shown as **`M01 OUTLET VALVE`** on the panels and `Water` on the mimic), and **right (white stub, blue handle up)** is the NaOH Tank outlet (shown as **`NaOH OUTLET VALVE`** on the panels and `NaOH` on the mimic).
- **Front-bottom of white `NaOH TANK`:** Small white pipe labeled **`PURGE VALVE`** — drains contaminated NaOH to Waste.

![L2 Boric Acid Tank and Purge Valve](manual_images/chem_boric_acid_tank.jpg)
*Chemical Treatment Room (L2 catwalk) — **`BORIC ACID TANK`** (100 kL). Notice the thick front-center orange outlet pipe has **no manual valve** (it feeds straight into the Boric Acid Dosing Pump → Core). The smaller orange pipe to the left is labeled **`PURGE VALVE`** for dumping contaminated boric acid to Waste.*

---

#### Station 3: Chemical Loading Room (L2) — Tanker Truck Unloading Panel & Wall Valves

![Chemical Transfer Panel in Chemical Loading Room L2](manual_images/panel_chemical_transfer.jpg)
*Chemical Loading Room L2 — **Chemical Transfer Panel**: **1 shared Transfer Pump (`R02`) serves all 3 tanks.** The valve icons (green = open, red = closed) above the **Diesel Fuel (`C03`)**, **Sodium Hydroxide (`C02`)**, and **Boric Acid (`C01`)** gauges are **read-only status indicators—not controls!** Also shows Transfer Pump status (`ACTIVATED`/`DRY`/`OVERLOAD`, truck presence/connection lights), the desk `TANK REFILLING` checklist, and `ENTRY GATE` switches.*

![Manual Chemical & Diesel Transfer Valves to the Left of the Chemical Transfer Panel](manual_images/valves_chemical_transfer.jpg)
*Wall directly to the **left of the Chemical Transfer Panel** (Chemical Loading Room L2): the **3 physical manual valves** controlling which tank receives flow from the single Transfer Pump—blue **`DIESEL FUEL`** (`C03`) to the left of the doorway, and white **`NaOH TANK`** (`C02`) + brown/orange **`BORIC ACID TANK`** (`C01`) to the right.*

---

### Managing Chemistry in *Nucleares*: Step-by-Step Playbooks

#### 1. Adding Boron ("Borating" — Reactivity Trim & Xenon Suppression)
- **No manual valves required:** The **Boric Acid Dosing Pump** connects directly from the 100 kL Boric Acid tank to the Core (no isolation valve to open).
- **Space Requirement (Common Gotcha!):** Boric acid is injected as a *liquid*. If your primary loop is 100% solid full, dosing stalls at `0 g/M`—briefly open **`RCV`** on the **Loop Overview panel** to bleed a small volume into the Primary Storage Tank so the pump has room to inject!
- **Procedure (Control Room or Chemical Treatment Room):**
  1. Confirm `BORIC ACID` tank has stock and the console Activation Lever LED is green.
  2. On the **`BORON PER MINUTE`** keypad, type your desired rate (`1–50 g/M` on starter pump) and press green **`SET`**.
  3. Watch `CURRENT` (`g/M`), `DOSED BORON`, and `TOTAL BORON` (`PPM`) climb. *(If `CURRENT` stays `000` despite primary room and tank stock, check the **Dosing Pump fuse box** in the Chemical Treatment Room!)*
  4. To stop dosing, type **`0`** and press **`SET`**.
- **Practical Strategy (*Advanced*):** Boron acts slowly—use **boron for steady base reactivity / Xenon control** and **control rods for immediate trims**. Pre-borating at startup (~300–3,000 ppm depending on fuel load) lets you park control rods high with generous maneuvering margin. In *Nucleares*, dissolved boron also **directly suppresses Xenon creation from Iodine** (~1% reduction per 100 ppm, down to 50% floor) and helps remove Iodine-135 (at 40% rate on *Advanced*). Keep Iodine activity rate gently below ~3.5–5 to avoid violent Xenon waves. *(Note: Full AO core maintenance resets core water and boron!)*

#### 2. Removing Boron ("Diluting" via the Ion Exchange Column)
Boron does not decay on its own—to lower core boron ppm without dumping primary coolant, run a sidestream through the **Ion Exchange Column** (does **not** reduce primary water volume!):
1. Check **`ABSORPTION CAPACITY`** on the panel—if it is near `0%`, regenerate the column first (Playbook 3 below).
2. Check the `ION EXCHANGE INLET` and `ION EXCHANGE OUTLET` indicator lights on the Control Room console (or `Outlet` / `Return` on the overhead mimic). If they are currently **`CLOSE`**, walk into the **Chemical Treatment Room (L1)** once and **manually OPEN** both green-pipe valves signed **`ION EXCHANGE INLET`** and **`ION EXCHANGE OUTLET`** *(pictured above)*—and confirm the L2 **`NaOH TANK`** and **`RINSE TANK`** outlet valves (`NaOH OUTLET VALVE` / `M01 OUTLET VALVE`) are **CLOSED**. *(Tip: Once open, you can leave both Ion Exchange valves open during normal operations so you can toggle filtration anytime from the Control Room—just remember to close them before cleaning the column with NaOH!)*
3. On the **`ION EXCHANGE`** control block in the Control Room (or Chemical Treatment Room), flip **`START`** and set pump speed (`SLOW` / `MEDIUM` / `FAST` or rotary dial). Watch **`FILTERED BORON`** rise and **`TOTAL BORON`** fall. *(Most of the time, low speeds like 1–10% are plenty!)*
4. When you reach your target boron ppm, flip **`ION EXCHANGE`** to **`STOP`**.

#### 3. Regenerating ("Cleaning") the Ion Exchange Column with NaOH
As the Ion Column absorbs boron, **`ABSORPTION CAPACITY`** drops toward `0%` and filtration slows down. You **must go to the Chemical Treatment Room** to clean it (the Control Room has no Cleaning Pump switch):
1. Stop boron filtration (**`ION EXCHANGE` → `STOP`**) and **manually CLOSE** **`ION EXCHANGE INLET`** & **`ION EXCHANGE OUTLET`** (L1 green pipes) to isolate the primary circuit.
2. Verify the **`SODIUM HYDROXIDE`** tank has stock and the **`WASTE TANK`** (200 kL) has space.
3. Walk up to the **Chemical Treatment Room L2 catwalk** and **manually OPEN** the white-pipe outlet valve on the left end of **`NaOH TANK`** feeding the center T-junction (shows as **`NaOH OUTLET VALVE`** on the panels; keep the opposing black **`RINSE TANK`** outlet valve / `M01 OUTLET VALVE` **CLOSED**).
4. At the **Chemical Treatment Room console**, turn ON **`ION EXCHANGE CLEANING SYSTEM`** (`START` + speed) and watch **`ABSORPTION CAPACITY`** and the **`ABSORBED BORON`** chart climb back to **100%** (exhaust drains automatically into the **200 kL Waste Tank**).
5. When regenerated, flip **`ION EXCHANGE CLEANING SYSTEM`** to **`STOP`** and **manually CLOSE the `NaOH TANK` outlet valve** before reopening the Ion Column to the primary loop.
6. **Rinse Water & Waste Tank Notes:**
   - *Rinse Water (`M01 OUTLET VALVE`):* Ion Column capacity restores directly from NaOH alone—flushing with Rinse Water afterward has no measurable effect or progress indicator. To refill the black `RINSE TANK` from Freight Pump `R01`, climb the black stairs on its side and open **`VALVE M01`** on top.
   - *Emptying the Waste Tank:* When the 200 kL Chemical Waste Tank fills up, scan/assign it to **AO** via Tablet Maintenance Tasks (`CHEMICAL WASTE` job).

#### 4. Coolant pH, Corrosion & Contaminated Tank Recovery
- **Not a Concern During Normal Operation:** You **do not** need to actively manage or adjust **`PRIMARY CIRCUIT pH`** during standard chemistry operations. Normal boric acid dosing, boron filtration, and isolated Ion Column cleaning will not push primary pH out of the green **7–9** band or corrode pipes (boric acid itself does not cause corrosion).
- **Only a Risk from Cross-Contamination:** pH shifts, pipe/pump corrosion, and loop contamination only become a concern if you **accidentally pump the wrong chemical or fuel into the wrong circuit**—for example, leaving multiple truck valves (`C01`/`C02`/`C03`) open while unloading (sending Diesel or NaOH into the Boric Acid tank), or opening **`NaOH OUTLET VALVE`** while the Ion Column is still open to the primary loop. Outside the **7–9** pH band, boron effectiveness drops by up to 20%, and acid corrosion starts below **pH 6**.
- **Cross-Contamination Recovery:** If you accidentally pump the wrong tanker into a tank (e.g., NaOH into Boric Acid or Diesel into NaOH), open that tank's physical **`PURGE VALVE`** (pictured on the front-bottom of **`NaOH TANK`** and front-left of **`BORIC ACID TANK`** above, or the fuel waste valve) to dump the contaminated mix and/or let AO clean it up.

#### 5. Unloading Chemical & Diesel Tanker Trucks (`R02` + `C01/C02/C03`)
> **Common Gotcha — 1 Pump, 3 Liquids, Manual Wall Valves:** The Chemical Transfer Station has only **one Transfer Pump (`R02`)** feeding all three tanks, and **there are NO valve controls on the Chemical Transfer Panel** (the green/red icons on the panel are status lights only, and the desk `TANK REFILLING` card does not remind you to switch valves!). The actual valves are the **three physical manual valves on the wall directly to the left of the panel** (flanking the doorway, pictured above).

- *Ordering:* Order Boric Acid, Sodium Hydroxide, or Diesel Fuel via the Tablet Marketplace (**order before 12:00** for same-day delivery; bad weather can delay/split shipments).
- **Loading Procedure:**
  1. **Open the matching manual valve and CLOSE the other 2:** In **Chemical Loading Room L2**, walk to the wall directly to the left of the panel, **open ONLY the valve matching the arriving truck** (**`C03`** = blue `DIESEL FUEL`, **`C02`** = white `NaOH TANK`, **`C01`** = orange `BORIC ACID TANK`), and **close the other two**. Verify on the Chemical Transfer Panel that **only 1 valve icon is green** and the other 2 are red! **NEVER leave multiple valves open at once**, or you will contaminate the other tanks with the wrong chemical/fuel. *(Pro tip: Once you've pre-set the wall valves, you can actually operate Step 2 from either the Chemical Loading Room panel OR remotely from the Control Room `CHEMICAL TREATMENT` desk!)*
  2. **Follow the `TANK REFILLING` guide printed on the station desk:**
     - Confirm `TANK TRUCK IN TRANSFER ZONE` is green → **1. Connect to fuel truck** (flip `CONNECT TO FUEL TRUCK` to `START`; `TANK TRUCK CONNECTED` turns green).
     - **2. Start pump & monitor fill level** (flip `RUN PUMP` to `START` and watch the target tank gauge fill).
     - **3. Stop pump when transfer is complete** (flip `RUN PUMP` to `STOP`).
     - **4. Disconnect fuel truck** (flip `CONNECT TO FUEL TRUCK` to `STOP`—the `ENTRY GATE` lifts automatically so the truck departs). Close the manual valve afterward so all lines stay safely isolated.

> ### Real-World Comparison: Chernobyl's Xenon Trap & PWR Chemistry (CVCS)
> - **The Chernobyl Xenon Prelude (April 26, 1986):** Before the fatal safety test, Chernobyl Unit 4 was held at half power for ~10 hours at grid-dispatcher request—building a massive **Iodine-135** inventory. When operators later dropped power to start the test, power plunged accidentally to ~30 MWth, plunging the core straight into a catastrophic **Xenon-135 Iodine Pit**. To pull the poisoned reactor back up to 200 MWth, operators withdrew almost all control rods far beyond safety limits—leaving the core completely stripped of emergency shutdown margin seconds before the test began!
> - **Real PWR Chemistry vs. *Nucleares*:** Real PWRs use **Lithium Hydroxide ($\text{LiOH}$)**—not caustic NaOH—to hold primary coolant mildly alkaline (~6.9–7.4 at operating temp) alongside dissolved **hydrogen gas ($\text{H}_2$)** to scavenge radiolytic oxygen and prevent stress-corrosion cracking. Also, real boron ($^{10}\text{B}$) has zero effect on $^{135}\text{I}$ decay—it only absorbs neutrons.

---

## 11. Auxiliary Power, Weather, City Compliance, Audits & Meltdown Response

### The Physics of Station Blackout (SBO) & Defense-in-Depth Power
A nuclear power plant is a paradox: it generates hundreds of megawatts of electricity, yet **it cannot safely shut down without reliable electricity of its own!** Even after a SCRAM stops fission instantly, radioactive fission products inside the core continue generating **decay heat (~6.5% of full power initially, ~1% hours later)**. Without electrical power to run pumps, valves, and instrumentation, decay heat boils away the coolant and melts the fuel.

That is why every nuclear station enforces **three redundant layers of internal (house) electrical power**:
1. **Offsite Grid Power (`External Energy Supplier`):** Primary house supply when the plant's own turbines aren't feeding it (billed daily in the Tablet Bank app; suffers scheduled outages on Normal/Advanced).
2. **Emergency Diesel Generators (EDGs — up to 2 Generator Groups):** Heavy industrial diesels that start in **Manual** (`Start`/`Stop`) or **Automatic** mode whenever offsite power fails (`Starting` light blinks green/yellow during priming/ignition; goes dark once online). Watch `% Fuel / Hour` and refill from the Diesel Reserve Tank (`C03`).
   - **CRITICAL IN-GAME HAZARD (Genset Room Wall Sign):** **`DANGER: Diesel generator may EXPLODE when blue fuel valve is open.`** Always close the manual blue fuel transfer valve on the diesel generator after refilling its internal tank and **before starting the engine**!
3. **Emergency DC Battery Rack:** Instant, zero-delay uninterruptible backup bridging the gap while diesel generators spin up (`Manual: Use/Charge` or `Automatic` mode).
   - **Battery Limits & Health:** You can install a maximum of **20 batteries total** across all classes; **batteries degrade in health with charge cycles** (inspect health in the info panel & backpack), and capacity counts only intact, charged cells!
   - **Total Blackout Behavior:** Plant alarm sirens and red beacons run on their own electrical bus—if *every* power source dies, alarms go eerily silent. *(Pro tip: if running on batteries with Dynamic Lighting enabled, turn off unnecessary room lights to stretch battery runtime!)*

### Weather, Seasons & Environmental Coupling
Each new game begins in a specific **Climate Zone & Season** tracked on the **5-Day Weather Monitor** above the control desk (`panel_control_room_live.jpg`):
- **Outdoor Air Temperature:** Directly impacts **Cooling Tower** heat-rejection efficiency (hot summer afternoons require faster Cooling Pump speeds; freezing winter nights chill the condenser effortlessly) and causes **Steam Generators and the reactor** to lose ambient heat every cycle!
- **Logistics:** Severe weather can delay or split supply and chemical truck deliveries—always keep comfortable reserves of boron, diesel, oil, and spare parts!

### City Relations, Service Compliance & NAEC Audits
- **How City Demand Scales:** Installed capacity counts every generator that has an installed steam turbine, recalculated once per day at midnight. Above **Operator Level 40**, city demand becomes independent of installed capacity. Watch **`TOTAL DEMAND = DAILY + EVENTUAL`** on the central Status Screen.
- **Permissions:**
  - *Startup Permission:* Always granted for the next full hour.
  - *Planned Shutdown:* 1-hour window at next full hour; on Normal/Advanced, **1 in 5 requests is randomly refused** (blocking further requests that day).
  - *Emergency Shutdown:* Never refused; cuts supply at next full hour and triggers an NAEC audit on Normal/Advanced.
- **Excess Delivery Tolerance (Normal/Advanced):** Delivering **100%–110%** of demand is completely penalty-free. Above **110%**, a 60-minute tolerance buffer drains at $2 \times (\text{delivery\%} - 100) / 150$ min per game minute (~7.5 h at 110%, ~3.75 h at 120%, ~45 min at 200%) and recovers 1 min/min once back ≤110%. At 0, the city disconnects you!
- **Operating Licenses & NAEC Audits (Normal/Advanced):**
  - Audits occur **every 5 days starting after Day 10**, plus after any emergency shutdown.
  - **What Fails an Audit:** Active fires, contamination/damaged hazmat suits, missing backup fuel, core temp >110% max (outside Maximum mode), destroyed parts, **wear >50%** (minor penalty; >90% major), or **integrity <90%** (Prestige penalty; **`<50%` integrity = CRITICAL, revokes 1 Operating License!**). You also lose a license if supply is cut for **12 game hours** without an approved shutdown (recover a license by maintaining minimum service compliance for 1 full game day).
  - **Audit Payday:** Delivering **≥90% of demanded MWh** since the previous audit pays **65,500 Prestige Points** (plus clean-audit prizes!).

### Operational Assistant (AO) & Plant Maintenance
- **AO (`TAB`):** Operates ~8–10 h per charge (unresponsive on charger; *Preventive Maintenance DLC* adds the localized **Wear Trends** app). Run **Preventive Maintenance Reports** and **Plant Situation Analyses** regularly. *(Warning: issuing any new command suspends AO's active operational automation!)*
- **What AO Repairs vs. Manual Operator Tasks:**
  - **Pipes, Vessels, Pumps & Core:** Handled by **AO** via Tablet Maintenance Tasks (AO generates repair tasks once a component exceeds **10% wear**). Core maintenance on *Advanced* is permitted once cooled below **130 °C**.
  - **Manual Tasks You Still Handle:** Refill circulation pump **oil**; swap burned **resistor blocks** while the bank is offline; repair accessible **cables** with the Clamp (fitted with resistors if energized); replace blown **fuses** (e.g., Control Rod Mechanical Room at the very bottom of containment!); manually open/close **`M01–M03`**, **`C01–C03`**, **Relief Tank drain**, and **blue diesel fuel valves**; operate the **Crane** manually if rod drive motors lock.

### Core Meltdown ("Core Fusion") Emergency Sequence
If cooling fails and fuel overheats into meltdown, a countdown begins with two choices:
1. **Attempt to Halt Fusion (Heroic Recovery):** Complete at least **2 of 3 objectives** before detonation:
   - *(a)* Manually insert all control rods using the overhead Crane (minimal rod damage).
   - *(b)* Extract and seal the melting fuel block inside a disposal capsule.
   - *(c)* Bring actual fuel temperature down via emergency cooling.
   - *Reward:* Major Prestige Points + post-incident repair bonus!
2. **Escape via Train:** Evacuates the island and restarts with **50% of your points, XP, and operator level** (minimum Level 1).

> ### Real-World Comparison: Fukushima Daiichi (2011) & Station Blackout
> - **Why Decay Heat + Station Blackout Is Nuclear's Ultimate Test:** When the March 2011 magnitude-9.0 earthquake struck **Fukushima Daiichi**, all operating reactors **SCRAMmed cleanly**—fission stopped immediately! Every Emergency Diesel Generator started on cue to pump cooling water for decay heat. Forty minutes later, a 14-meter tsunami flooded the low-lying diesel generators and DC battery switchgear rooms, triggering a **Total Station Blackout (SBO)**. With zero electricity to power cooling pumps or relief-valve controls, residual **decay heat** boiled dry the reactor vessels over the next 1–3 days and melted three cores. Modern post-Fukushima nuclear plants ("FLEX" upgrades) now stage waterproof bunkered diesel generators, elevated battery rooms, and mobile trailer-mounted pumps to guarantee decay-heat cooling under any conceivable catastrophe!

---

## 12. Operator Playbook: Complete Checklists & Emergency Diagnostics

### A. Cold-and-Dark Reactor Startup
1. **Energize Plant & Panels:** Confirm house power (External Supplier, Diesel Gen—*blue fuel valve CLOSED!*—or Batteries) → flip **Panel Activation Levers** ON → set `OPERATING MODE` to **`NOMINAL`**.
2. **Align All Valves (`Loop Overview` & `Drain System`):**
   - Active loop valves (`C1–C6` on 1-loop start; add `A1–A6`/`B1–B6` for multi-loop) = **`100%`**.
   - `RCV`, `CST DRAIN`, all `VENTS`, and all `DRAIN VALVES` (`DV01–03`, Condenser Drain) = **`000%`**.
   - **Snap every 3-position valve switch back to `OFF`** once movement finishes!
3. **Verify Water Inventories (`Coolant System` & `Pressurizer`):**
   - Core Pool (`Core Outer Vessel`) = **`100%`** (biological shielding!).
   - Primary `OVERALL` (≥80%), `CORE VESSEL`, Condenser `FILL LEVEL`, and Pressurizer `FILL LEVEL` (**~50%–60%**) all in green.
   - Confirm `EXTERNAL RESERVOIR` and `INTERNAL TANK` (`M03`) have healthy reserves.
4. **Pressurize Primary Loop FIRST:** Turn `PZR THERMOSTAT` & `HEATERS` **ON** → heat Pressurizer to **~350 °C / 160 bar** (`NOMINAL PRESSURE` + `NOMINAL TEMPERATURE` lit) so primary water stays subcooled!
5. **Start Circulation Pumps Gently:**
   - Primary Pump (`03`, or active loops): **20%–50%** *(start low on low-demand early saves!)*.
   - Secondary Pump (`03`): **15%–25%**.
   - Condenser Cooling Pump (`D1`): **10%–25%** *(adjust for outdoor season)*.
6. **Pre-Borate Primary Loop *(Optional — Advanced / Chemistry Enabled)*:**
   - Before going critical, dose **Boric Acid** from the Control Room `CHEMICAL TREATMENT` console (e.g., **~2,000–3,500 ppm** for a 3-bay *Advanced* core; lower for 1 bay). Leave slight headroom below 100% primary fill—or briefly pulse **`RCV`** on the **Loop Overview panel**—so the dosing pump has space to inject liquid.
   - Pre-borating suppresses Xenon-135/Iodine-135 buildup from the start (avoiding a reactivity bump when adding boron after Xenon has already accumulated) and gives steadier reactivity control with more rod-withdrawal margin.
7. **Confirm Rods & Request Permission:** Verify Control Rods are **`100.0%` inserted**, active `CONTROL ROD BANKS` switches are **ON** *(Banks 1–3 on Advanced!)*, and `CONTROL ROD MOTOR POWER` is ~25%. Request **City Startup Permission** on the Tablet.
8. **Load Fuel & Approach Criticality:**
   - On the **Fuel Panel**, select loaded bay(s) on `FUEL CELL BAY` keypad (hatch `SHUT`) → press **`LOWER PISTON / LOAD FUEL`**.
   - Withdraw active rod banks in **small steps** (`100% → 95% → 90% → 85%`, or further if you pre-borated), pausing between moves to watch `REACTIVITY`.
   - The moment `CRITICAL MASS` lights and `REACTIVITY` tips gently into `HEAT`, stop withdrawing! As `INTERNAL TEMPERATURE` approaches your target (**~260–300 °C** for low early demand, **~320–350 °C** for higher output), nudge rods back in 1%–2% until `REACTIVITY` parks squarely on **`CONSTANT`**.

### B. Stabilization, Vacuum & Grid Synchronization
1. **Warm Up Steam Generators:** Let primary heat bring active SG(s) into green pressure (**~50–70 bar**; alarm at 100 bar).
2. **Pull Condenser Vacuum BEFORE Spinning Turbines:**
   - Confirm **`CONDENSATE RETURN VALVE` = `000%` (CLOSED)**.
   - Start **`ELECTRIC VACUUM PUMP`** in **`STARTUP MODE`**; open `TURBINE BYPASS` slightly (if warming up via bypass) + open **`SMSI`** (`Startup Motive Steam Inlet`) to feed the Retention Tank.
   - Once Condenser `PRESSURE` hits **≤0.1 bar** (`VACUUM` high green), switch Vacuum Pump to **`OPERATIONAL MODE`**.
3. **Spin Up Turbines & Balance Secondary Flows:**
   - Open **`MSCV`** smoothly (base pipe cap **50 kg/min** at 100%; nominal ~66%) while closing `TURBINE BYPASS` toward `0%`.
   - Tune `SECONDARY PUMP SPEED` so the SG **`BALANCE`** 3 bars (`RETURN FLOW | EVAPORATION | STEAM OUTLET`) stand level and Condenser `EXTRACTION ≈ CONDENSATE FLOW`.
   - **Optional Ejector-Only Handoff (saves power):** Once steady turbine steam exceeds **~5–10+ kg/min** with Retention Tank in green, switch `ELECTRIC VACUUM PUMP` **OFF**, open **`CONDENSATE RETURN VALVE`** (e.g., `1%–5%+`), and open **`OMSI`** (`70%–100%`)—confirm vacuum holds steady!
4. **Synchronize to City Grid:**
   - Confirm at least one **Transformer is connected** (`CONNECTED TRANSFORMERS` lit) and Resistor Banks (`MAIN` + `AUTO BYPASS`) are armed as a safety net!
   - Select active turbine on **`TURBINE SELECTOR`** → confirm `MINIMUM TORQUE REACHED` (torque > 3), `STABLE RPM`, `GEN`, and `GRID` lights.
   - Match **Voltage (`V`)** (`FIELD EXCITATION RAISE/LOWER`) to `GRID` (`~22,000 V`) and **Speed** (`RPM RAISE/LOWER` / fine MSCV) to **`3060 RPM` (`50.0 Hz`)**.
   - Press **`CIRCUIT BREAKER CLOSE`** as the Synchroscope LED aligns at **12 o'clock (`0`)** with **`SYNC`** lit!
5. **Follow City Demand:** Match `GENERATED LEVEL` to **100%–110%** of `DAILY + EVENTUAL` demand; enable `TORQUE STABILIZER` only once steady inside nominal operating range; smoothly trim reactor power/MSCV so Resistor Banks stay cool and idle.

### C. Routine Control-Room Scan (Every Few Minutes)
1. **Main Status Screen:** `DAILY + EVENTUAL` demand vs. `DELIVERING`, `SERVICE COMPLIANCE` %, and next Audit countdown.
2. **Core & Pressurizer:** `VESSEL PRESSURE` (~160–192 bar), `WATER TEMP < SATURATION TEMP`, `REACTIVITY` centered on `CONSTANT`, `XENON-135` / `IODINE-135` trends, `EFFICIENCY FACTOR` >95%, `THERMAL FACTOR` (fuel life), `STEAM LEVEL` dark.
3. **Steam Gen & Condenser:** SG `BALANCE` 3 bars equal, SG `COOLANT VOLUME` (25%–75% green), SG `PRESSURE` (~60 bar, <100 bar), Condenser `VACUUM` ≥90% (`≤0.1 bar`), `RETENTION TANK LEVEL` (green) & `PRESSURE` (low).
4. **Distribution & Logistics:** Transformer load **≤120%**, Turbine torque **<100%** (alarm >110%), Resistor temps cool, pump oil/wear (service ejector/vacuum pump **<50% wear**, cooling pump **<70% wear**, keep all audited gear **≤50% wear** and **≥90% integrity**).

### D. Fuel Loading / Unloading (`FUEL PROTOCOL` Desk Card)
1. **Drain Core Pool to ≤50%** (`CORE POOL PUMP → REMOVE`) until **`SAFE TO OPEN`** lights up.
2. **Set `OPERATING MODE` to `SHUTDOWN`** *(required for spent fuel >30% fill with broken seal; wait until fuel ≤60 °C—keep `THERMAL CONTROL` ON!)*.
3. Select target bay on `FUEL CELL BAY` keypad (verify **`APPLY TO ALL BAYS` is `OFF`**).
4. Press **`RAISE PISTON / UNLOAD FUEL`** (wait for hatch `SAFE` light) → press **`OPEN HATCH`**.
5. Use Tablet **Operational Tasks / Crane** app to insert fresh fuel or extract spent fuel into an **open** disposal cask.
6. Press **`CLOSE HATCH`** → press **`LOWER PISTON / LOAD FUEL`** (breaks seal on fresh fuel).
7. **Refill Core Pool to 100%** (`CORE POOL PUMP → LOAD`) → return `OPERATING MODE` to **`NOMINAL`**.

### E. Controlled Maintenance Shutdown
1. Request **City Shutdown Permission** on Tablet (note 1-in-5 refusal chance on Normal/Advanced); at the approved hour, open generator circuit breakers and switch `OPERATING MODE` to **`SHUTDOWN`**.
2. Insert **Control Rods to `100.0%`** (verify `EFFICIENCY FACTOR` >95% so fission actually stops; inject boron if needed!).
3. **Keep Primary Circulation Pump, Secondary Pump & Condenser Cooling Pump running** to carry away **decay heat** (on *Advanced*, decay heat runs at 6.5% for 120 minutes; dump residual steam via Bypass/Condenser or drain & refill SGs with cold condensate to speed cooldown).
4. Once cooled (**<130 °C** unlocks core maintenance on *Advanced*; **≤60 °C** for safe fuel unloading), run AO Maintenance Tasks (remember AO repairs items with **>10% wear**) and swap any worn rods/fuel before restarting!

### F. Rapid Emergency Troubleshooting Matrix

| Symptom / Alarm | Root Cause | Immediate Operator Action |
| :--- | :--- | :--- |
| **`STEAM LEVEL` yellow/red** or `WATER TEMP` nearing `SATURATION TEMP` | Primary subcooling lost (pressure too low or core too hot) | Boost `PZR HEATERS` (raise pressure), insert control rods gently, verify primary volume (`OVERALL` green) and boost primary cooling. |
| **Core stays reactive at `100.0%` rods** | Degraded control rods (`EFFICIENCY FACTOR < 95`) or thermally locked red rods | Inject **Boric Acid** immediately to kill reactivity; cool core; replace worn/damaged control rods via Crane once safe. |
| **SG `PRESSURE` climbing past 85–100 bar** & `WATER IN` drops to 0 | Steam outflow blocked, OR SG went **liquid-locked** ($T_\text{sat} > T_\text{water}$) | Open `MSCV` / `TURBINE BYPASS` / `PRESSURE RELIEF VENTS`. If **zero steam leaves despite open valves**, briefly open **SG Drain Valve (`DV01/02/03`)** on Drain System panel and cut primary heat! |
| **Turbine losing integrity / sluggish torque** despite high SG pressure | **Condenser Vacuum lost** (`PRESSURE > 0.1 bar`) or **No Transformer connected** | Check Condenser `VACUUM`, Retention Tank level (empty or flooded?), Vacuum Pump/Ejector wear (<50%!), and Cooling Pump `D1`. Verify active **Transformer** is switched ON! |
| **Electric Vacuum Pump failing / damaged** | `CONDENSATE RETURN VALVE` left open while pump ran, or Retention Tank ran dry | Close **`CONDENSATE RETURN VALVE` to `000%`** immediately; feed motive steam (`SMSI`/`OMSI`) to restore Retention Tank level; have AO repair pump. |
| **Reactor power sagging steadily** with rods untouched | **Xenon-135 buildup** (or fuel burnup / low `THERMAL FACTOR`) | Smoothly withdraw control rods slightly or filter boron via Ion Column; keep changes gradual to avoid triggering bigger Iodine→Xenon oscillations. |
| **City tolerance draining / `DEMAND EXCEEDED`** | Delivering >110% of `DAILY + EVENTUAL` demand | Arm Resistor Banks (`MAIN` + `AUTO BYPASS`), open `TURBINE BYPASS` briefly if needed, and smoothly reduce core heat/MSCV so resistors don't overheat. |
| **Transformer losing integrity** | Load exceeding **120%** of connected transformer capacity | Connect an additional Transformer, reduce generation / shunt surplus via resistors, or install `Overload Protection` upgrades. |
| **Diesel Generator explodes or won't power plant** | **Blue manual fuel valve left open**, out of fuel, or switched off | **Always close the blue fuel valve** on the diesel engine before starting! Check `C03` fuel reserve and Genset Room switches. |
| **Cannot fill Core Pool Tank or Primary Tank** | Wrong manual valve lineup (`M01`/`M02`/`M03`) | Check `Charging system` screen: open **only `M02`** (Core Pool Tank) or **only `M03`** (Primary Tank) in Reactor Core Containment Room L0; run `R00` & `R01`. |
| **Control Rods won't move & AO finds no fault** | Blown fuse in **Control Rod Mechanical Room** (bottom of containment) | Grab a spare fuse, take the stairs all the way down to the bottom of the reactor core room, and replace the blown fuse! |

---

## 13. Visiting the Core: Walking Inside the Reactor Vessel

Ever wanted to walk right inside a nuclear reactor? In *Nucleares*, you actually can *(strongly **not** recommended in real life!)*.

The *Nucleares* reactor vessel is split into **two accessible internal floors**:
- **Upper Core Floor:** Houses the upper half of the control rod assemblies. To visit it, drain the surrounding **Core Pool** using **`CORE POOL PUMP → REMOVE`** on the **Freight Pump Console**. *(Warning: Climbing down a ladder into a flooded pool can drown you!)*
- **Lower Core Floor:** Houses the **fuel cells** themselves. To enter safely, you must drain the **Core Pool** *and* completely drain the **Core Vessel**—which takes a while! With the reactor cold and shut down, open **`RCV`** (`Recirc Valve`) on the **Loop Overview panel** to drain primary coolant into the Primary Circuit Storage Tank (also open **`CST DRAIN VALVE`** on the Loop Overview panel if the storage tank fills up) and wait until the **`CORE VESSEL`** gauge reads **zero**. *(Note: Do **not** use `VENT CORE VALVE 01` on the Drain System panel for this—it only vents steam/vapor in emergencies and will not drain liquid water from the core!)*

![Core Vessel Gauge Reading Zero](manual_images/core_vessel_empty.png)
*Wait until the **`CORE VESSEL`** level gauge drops all the way to **`0`** (red light lit)—if water remains inside, the lower floodgate desk will refuse with `Hatch is submerged`.*

### How to Get Inside
1. With the reactor cold and both the Core Pool and Core Vessel completely drained, walk into the **Fuel Distribution Hall** (Containment) and descend the long staircase down to the reactor access levels.
2. At the **`LOWER CORE`** entrance, use the small console on the right to open the **lower floodgates**, then press the red button beside the glowing green indicator to swing open the giant armored **`LOWER CORE`** pressure door and extend the walkway straight inside:

![Open Lower Core Armored Pressure Door and Floodgate Console](manual_images/core_lower_door.jpg)
*The armored **`LOWER CORE`** pressure door swung open (green access light lit, floodgate console on the right). Remember to close both the armored door and floodgates afterward—their status lights (`CORE ACCESS GATE OPEN`, `CORE FLOODGATE OPEN`, `UPPER CORE...`) appear on the Control Room's Containment Building Panel!*

3. Step across the bridge into the heart of the vessel. With a fuel cell lowered into its bay, you can stand inches away from an **unsealed fuel cell** surrounded by the green control rods.

![Inside the Drained Reactor Core Next to an Unsealed Fuel Cell](manual_images/core_inside_fuel.jpg)
*Inside the drained Lower Core: an unsealed, glowing cyan fuel assembly seated in its central bay, ringed by the control rod cluster.*

> ### Real-World Comparison: Could You Ever Walk Inside a Real Reactor Vessel?
> - **No Side Doors at 155 Bar:** A real PWR Reactor Pressure Vessel is a seamless forged steel cylinder with walls **20+ cm (8+ inches) thick** engineered to contain 155–160 bar of superheated water and intense neutron bombardment for 60+ years. It has **no side floodgates or walk-in armored doors**—the only way in is unbolting the massive hemispherical top head during a refueling outage, while flooding the entire cavity above it with **7–10 meters of borated water** for radiation shielding.
> - **Why Pulling Control Rods to `0%` Does Nothing in a Dry Core:** In both *Nucleares* and real Pressurized Water Reactors, **water is the neutron moderator**. Without water to slow fast fission neutrons down to thermal speeds, $^{235}\text{U}$ cannot sustain a chain reaction—even with every control rod completely withdrawn!
> - **Fresh vs. Irradiated Fuel (Why Standing Next to Fresh Fuel Doesn't Kill You):** Surprisingly, standing inches from a **brand-new, un-irradiated** uranium fuel assembly is safe in real life too! Fresh enriched $\text{UO}_2$ (3–5% $^{235}\text{U}$) emits weak alpha particles completely stopped by its zirconium cladding (technicians inspect fresh assemblies up close wearing clean cotton gloves). Fuel only becomes lethally radioactive **after undergoing nuclear fission**, when it fills with intense gamma-emitting fission products ($^{137}\text{Cs}$, $^{131}\text{I}$, $^{90}\text{Sr}$). *(Similarly, in *Nucleares*, intact fresh fuel at 100% integrity won't irradiate the core room—radiation zones trigger once fuel is mechanically ruptured by dropping it, overheated/damaged below 100% integrity, or thermally stressed while hot. And the dramatic cyan glow in dry air is pure artistic license: real Cherenkov radiation only glows underwater!)*
