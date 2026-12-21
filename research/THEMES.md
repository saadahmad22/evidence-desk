# Research themes

The research-theme list: the first shared research central holds (DESIGN.md §1.1, the news-digest row; OQ 9a (i)).
Each theme is a line of technology news that may move a part of the economy: a reason to look, never a number and never
a verdict. Themes only. The list names no company, no ticker, no basket, no grade, no run and no date of a run, and
nothing about anyone's portfolio; a fork maps a theme to companies in its own knowledge map (`input.coverage-map`, its
`source_themes` and `graphs/`), and that mapping never comes back here (OQ 8 (b)).

Its check is `scripts/theme_list_check.py` (run it after any edit; `--selftest` proves the check). It refuses a row whose
text holds a ticker or a company name from SEC's registrant list, a date, a quotation, a holding or verdict word, or a
link; and an id that is not `T<n>` or is used twice. The ids are stable: a fork's map keys its themes by them, so a
theme is never renumbered, and a retired theme keeps its row with `retired` in the last column.

| Id | Theme | What it covers | Status |
|---|---|---|---|
| T1 | Cyberattacks on critical infrastructure by state actors | attacks on power, water, transport and industrial control networks attributed to governments, and the defence work they set off | active |
| T2 | Public money for quantum machines and research | government funding programmes for quantum hardware, software and research centres, as distinct from private promotion | active |
| T3 | Power and water as the limit on the grid and on datacentres | electricity supply, transmission and substation equipment, and cooling water as the constraint on new computing capacity | active |
| T4 | Diverging rules for artificial intelligence | one jurisdiction loosening its rules while others tighten theirs, and the compliance work that follows | active |
| T5 | Migration to post-quantum cryptography | replacing public-key cryptography in products, networks and identity systems before quantum attacks are practical | active |
| T6 | Tampering with machine-learning models, and the safety of open-weight models | poisoned training data, altered weights, and the tools that detect them | active |
| T7 | Security built into hardware | graphics processors, industrial controllers and robots as attack surfaces, and the chips and firmware that defend them | active |
| T8 | Optical and next-generation wireless transmission research | optical links, undersea and terrestrial fibre, and the research behind the next wireless standard | active |
| T9 | Silent data corruption in processors at datacentre scale | chips that compute wrong answers without raising an error, and the testing and redundancy that catch them | active |
| T10 | Pervasive augmented reality as civic infrastructure | headsets, mapping and spatial data used in public services | active |
| T11 | Tracing the sources of surface-water pollution | sensing, sampling and modelling that attribute contamination to its source | active |
| T12 | Instrumented care outside the hospital | wearable and home monitoring devices, remote patient data and the services built on them | active |
| T13 | Integrity monitoring of built infrastructure | sensors and inspection for bridges, tunnels, pipelines and buildings | active |
| T14 | Computational readout of the clinical specimen | digital pathology, slide scanning and software that reads samples | active |
| T15 | Deterministic real-time control in process plants | industrial control systems, time-sensitive networking and the automation platforms that run plants | active |
| T16 | Volumetric capture of the built and cultural environment | scanning, photogrammetry and three-dimensional models of buildings and heritage sites | active |
| T17 | Inference on constrained devices | neural accelerators moving into microcontrollers, and the software that runs models on them | active |
| T18 | Hardware-rooted memory safety and side-channel hardening | memory tagging, capability hardware and defences against timing and power leaks | active |
| T19 | Farm-to-fork sensing | crop-stress spectroscopy, connected farm networks and food traceability rules | active |
| T20 | Hazard response | wildfire, severe weather, hurricanes and particulates, and where to place disaster sensors | active |
| T21 | Measured motor function | sensing gait and movement for movement disorders, rehabilitation and dementia care at home | active |
| T22 | The driver as a monitored component | the takeover from partial automation, driver monitoring, truck-cab interfaces, and trailer and warehouse fleets | active |
| T23 | Genetic material as a storage medium | writing, keeping and reading data in synthetic molecules | active |
| T24 | Water systems run as sensed networks | leak detection across utilities, wastewater state, source and inland water quality, and wastewater epidemiology | active |
| T25 | Metals, composites and additive manufacturing | alloy property and corrosion prediction, weld-joint quality, surface and composite-damage inspection, and multi-axis printing of parts | active |
| T26 | Rotating-machine reliability | bearing fault diagnosis, aero-engine bearing life, roller-bearing lubrication and wind-blade monitoring | active |
| T27 | Medical imaging made from less | volume images from one panoramic radiograph or two radiograph views, accelerated magnetic resonance imaging, and robotic ultrasound | active |
| T28 | Battery-free backscatter and radio-tag sensing | sensors that power themselves from the signal that reads them, and the tags and readers they need | active |
