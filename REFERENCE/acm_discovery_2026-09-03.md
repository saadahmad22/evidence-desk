# ACM-grounded discovery — 2026-09-03

> **A dated research artifact, not advice and not a recommendation list.** This is the raw output of one
> discovery run, kept because it shows the method: themes taken from primary research literature, mapped to
> second-order companies, screened, and then judged against the run's own objective — which **it failed**, and
> says so in §"The uncomfortable conclusion".
>
> **Three things to know before reading the rankings.** (1) Every price, market cap and ratio is as of
> 2026-09-03 and is now stale. (2) The rankings were computed against a *stated mandate*, not
> absolute quality: a hypothetical book concentrated in the same AI-capex factor these themes sit on, so they
> favour what such a book would not already own. They are **not transferable**. (3) Several screen figures are
> marked as *estimates* or *computed rather than read off a filing*; the per-candidate verification notes,
> §6 "Open verification items in this report" and the "Secondary" note after it name them. **Nothing here has been re-verified since.**


## Themes

[
 {
  "key": "memory-tier-inference",
  "name": "The KV-cache memory tier: HBF, CXL and 3D-DRAM attacking HBM from below and from the side",
  "description": "Model quality has stopped being the scarce input; cost-per-useful-output has replaced it, and the specific thing that costs money is where you park terabytes of reusable KV state and MoE expert weights. Four independent scans converge on the same architectural answer: a tiered memory system \u2014 HBM, then package-local High-Bandwidth Flash over UCIe, then CXL-attached DDR5 pools, then NVMe \u2014 plus prefill/decode disaggregation so the tiers can be sized separately. This is the only theme in the batch where a brand-new hardware standard (30 days old), a wave of academic characterisation papers, a hyperscaler production disclosure, and a practitioner-press framing all landed inside the same 60 days.",
  "new_vs_background": "BACKGROUND: HBM scarcity and CXL enthusiasm have been narrative since 2022; KV-cache optimisation papers have been continuous for two years. NEW IN 60 DAYS: (1) SanDisk and SK hynix published the FIRST OCP technical specification for High-Bandwidth Flash at FMS 2026 (Aug 4-6 2026) \u2014 up to 512GB per stack, ~0.4-3.0 TB/s in three grades, UCIe to the xPU; (2) five independent arXiv characterisation papers appeared 8-21 days later (Aug 12-25) and are notably NEGATIVE \u2014 2608.11668 measures a 2-5.5x end-to-end latency regression when HBF is dropped under an SSD-style offload stack, which is the signature of a technology that just became real enough to disappoint people; (3) Meta disclosed at ISCA (Jun 29 2026) that its Vistara CXL ASIC is in production across MILLIONS of servers, reusing installed DDR4 in DDR5-only machines for up to 25% fewer inference servers; (4) the first silicon-proven CXL port-based-routing fabric switch was presented back-to-back with it; (5) SIGCOMM 2026 (Aug 17-21) opened the entire conference with an 'LLM Inference & Serving' session including a CXL expander that replaces NVMe staging. COUNTERCURRENT worth carrying forward: JEDEC raised the HBM4 stack-height limit, keeping HBM4 on microbumps and pushing memory hybrid bonding out to HBM4E/HBM5 \u2014 this defers, not cancels, the bonding-tool leg of the chain.",
  "implication_chain": "MoE expert weights and multi-turn agentic KV state exceed HBM capacity and HBM cost/bit -> serving stacks split memory into tiers (HBM / package-local HBF over UCIe / CXL-attached DDR5 pools / NVMe) and split prefill from decode onto separate nodes with prefix-affinity routing -> this creates demand for (a) stacked NAND with a UCIe PHY and direct GPU paths, (b) CXL memory controllers, PCIe/CXL switches and E3.S / add-in-card memory modules, (c) DDR5 RDIMM/MRDIMM interface chipsets running at 9600 MT/s, (d) DRAM stacked under logic (3D-DRAM accelerators), and (e) test capacity for 8-hi/16-hi known-good-die stacks that now carry a high-speed serial PHY -> suppliers are memory ATE and handler vendors, CXL controller and module makers, memory-interface IP/chipset licensors, hybrid-bonding and die-to-wafer tool makers, and 2.5D/3D ASIC design-service houses. Note the second-order twist in Meta's paper: it expands memory-CONTROLLER TAM while DEFERRING replacement-DRAM bit demand.",
  "evidence": [
   {
    "claim": "First OCP technical specification for High-Bandwidth Flash published at FMS 2026: up to 512GB per stack on 8-hi/16-hi NAND, three bandwidth grades ~0.4-3.0 TB/s, connected to the xPU over UCIe. Consortium members named: SanDisk, SK hynix, Google, Tenstorrent.",
    "source": "SK hynix newsroom / SanDisk investor relations",
    "url": "https://news.skhynix.com/en/hbf-at-fms-2026/",
    "date": "2026-08-04"
   },
   {
    "claim": "Standardisation announcement confirming the two co-authors of the HBF spec.",
    "source": "SanDisk IR",
    "url": "https://investor.sandisk.com/news-releases/news-release-details/sandisk-and-sk-hynix-advance-global-standardization-high",
    "date": "2026-08-03"
   },
   {
    "claim": "Five arXiv HBF papers in 14 days, none of which existed before the spec. 2608.11668v3 measures a 2-5.5x end-to-end latency regression under a naive Mooncake-style offload stack; 2608.14333v1 argues a direct GPU-to-HBF path bypassing the HBM base die is required; 2608.25062v1 (FLINT) and 2608.13868v1, 2608.13127v2 complete the cluster.",
    "source": "arXiv cs.AR / cs.DC",
    "url": "https://arxiv.org/abs/2608.11668",
    "date": "2026-08-12"
   },
   {
    "claim": "46 papers in the 45-day window with KV cache / prefill / disaggregated serving in the TITLE alone \u2014 the largest systems cluster in cs.AR+cs.DC. Includes HyMCache CXL memory rack (2607.18141v3, 07-20), 'An Internet for the KV Cache' (2608.01526v1, 08-02), switched CXL memory pooling transport (2608.21731v1, 08-22).",
    "source": "arXiv API scan, 6,311 in-window records",
    "url": "https://arxiv.org/abs/2608.01526",
    "date": "2026-08-02"
   },
   {
    "claim": "ISCA 2026 industry track: d-Matrix Raptor, the first 3D-DRAM accelerator for generative inference \u2014 ~32GB 3D-DRAM per card at ~100 TB/s, ~0.37 pJ/bit vertical interface, claimed 4.7x throughput vs HBM designs.",
    "source": "ISCA 2026 industry track paper (53rd ISCA, Raleigh NC, Jun 27 - Jul 1 2026)",
    "url": "https://ramyadhadidi.github.io/files/dMatrix-Raptor-ISCA.pdf",
    "date": "2026-06-29"
   },
   {
    "claim": "Meta's Vistara: a CXL ASIC in production across millions of servers, reusing DDR4 in DDR5-only servers, claiming up to 25% fewer inference servers for disaggregated workloads. Full path from ASIC design through OS support to hyperscale deployment.",
    "source": "ISCA 2026 industry track",
    "url": "https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf",
    "date": "2026-06-29"
   },
   {
    "claim": "Silicon-proven unified low-latency CXL controller and port-based-routing switch (Panmnesia, private) presented back-to-back with Vistara.",
    "source": "Blocks & Files",
    "url": "https://www.blocksandfiles.com/architecture/2026/06/26/panmnesia-boosts-cxl-scale-with-fabric-switching-meta-repurposes-old-dram-with-cxl/5263151",
    "date": "2026-06-26"
   },
   {
    "claim": "ISCA 2026 saw 850 regular-track submissions, +49% YoY, 18.9% acceptance, and added a fourth parallel track for the first time. LLM sessions x5, PIM/PNM x3, ML accelerators x2. One of two best papers is 'Patterns Behind Chaos: Forecasting Data Movement for Efficient Large-Scale MoE LLM Inference' (Samsung Semiconductor + NVIDIA authors).",
    "source": "SIGARCH ISCA 2026 trip report / ISCA program",
    "url": "https://www.sigarch.org/isca-2026-trip-report/",
    "date": "2026-07-05"
   },
   {
    "claim": "SIGCOMM 2026 session 1 of the entire conference is 'LLM Inference & Serving', and includes 'Replacing NVMe Staging in LLM Inference with a High-Bandwidth CXL Memory Expander with an On-Device DMA Controller' (DOI 10.1145/3789240.3822568) plus 'TurboBus: Pooling PCIe Bandwidth for LLM Workloads via Scale-Up Fabrics'.",
    "source": "ACM SIGCOMM 2026 program, Denver, Aug 17-21 2026",
    "url": "https://conferences.sigcomm.org/sigcomm/2026/program/papers/",
    "date": "2026-08-17"
   },
   {
    "claim": "Practitioner framing: the mechanisms that make production inference affordable are the same ones that dissolve two decades of isolation and recovery guarantees \u2014 distributed systems lessons from serving inference.",
    "source": "Sabina Anja, ACM Queue",
    "url": "https://queue.acm.org/doi/10.1145/3831358",
    "date": "2026-08-13"
   },
   {
    "claim": "'A model may have a strong benchmark score and still be a poor choice if each useful output requires too much compute, memory, energy, or serving infrastructure' \u2014 compute efficiency reframed as the model architecture decision.",
    "source": "Hazel Raoult, BLOG@CACM",
    "url": "https://cacm.acm.org/blogcacm/why-compute-efficiency-is-the-new-model-architecture/",
    "date": "2026-09-02"
   },
   {
    "claim": "Hybrid bonding demand datapoint and its counter-signal: BESI Q1 2026 orders EUR 269.7m, more than double YoY, hybrid-bonding units above prior peak, adoption at 20 customers \u2014 but JEDEC's raised HBM4 stack-height limit keeps HBM4 on microbumps and pushes memory hybrid bonding to HBM4E/HBM5.",
    "source": "Bits&Chips",
    "url": "https://bits-chips.com/article/besi-faces-longer-wait-as-sk-hynix-pushes-hybrid-bonding-to-hbm5/",
    "date": "2026-06-01"
   },
   {
    "claim": "Stacked-memory test capacity is the constrained downstream step: ATE lead times exceed 6 months and memory-test unit ramp is 3,000 to 5,000 units in 2026; known-good-die test flows for advanced HBM already exist and HBF adds a second stacked-memory test TAM on top.",
    "source": "DigiTimes / RCR Wireless",
    "url": "https://www.digitimes.com/news/a20260116PD217/demand-advantest-equipment-hbm-2026.html",
    "date": "2026-01-16"
   }
  ],
  "candidate_categories": [
   "Automated test equipment for stacked memory: known-good-die probe, memory handlers, burn-in",
   "CXL memory controller silicon and PCIe/CXL switch silicon",
   "Memory module OEMs shipping CXL E3.S and add-in-card memory expanders",
   "DDR5 RDIMM/MRDIMM interface chipsets (RCD, PMIC, SPD hub) and memory-interface IP licensors",
   "Die-to-wafer hybrid bonding and advanced packaging capital equipment",
   "2.5D/3D ASIC design services and advanced-packaging design houses",
   "NAND producers with a stacked high-bandwidth-flash roadmap (non-US listings included)",
   "UCIe / chiplet die-to-die interface IP vendors",
   "Optical and electrical retimer / signal-conditioning silicon for scale-up fabrics"
  ]
 },
 {
  "key": "optical-fabric-inference",
  "name": "Optical circuit switching crosses the cost line \u2014 and inference, not training, is now the justification",
  "description": "Photonic fabrics have been 'coming' since 2021. In this window they got a hard economic number, a top-tier best paper, a dedicated conference session, and a standards-body project \u2014 and the justification quietly switched from training scale-out to inference prefill. The supplier set is unusually small and the true bottleneck sits one layer below the obvious optics names, at the compound-semiconductor substrate.",
  "new_vs_background": "BACKGROUND: co-packaged optics roadmaps, Google's OCS deployments, and generic 'AI needs more bandwidth' commentary. NEW IN 60 DAYS: (1) SIGCOMM 2026 (Aug 17-21) gave a co-best-paper to a PROGRAMMING LANGUAGE for silicon photonics \u2014 a field only writes a language for something it expects to build repeatedly \u2014 and ran a dedicated 'Optical & Photonic Fabrics' session plus a HotOptics workshop; (2) the Opus paper put a testbed-validated 23x network power reduction and 4x cost saving on replacing high-radix electrical switches with OCS at the rail layer, scaled to 2,048 GPUs on Perlmutter; (3) two arXiv papers dated Sep 1 2026 justify photonics specifically on INFERENCE PREFILL at 1K/128K/1M context, not on training; (4) Shiftfly (Aug 1) quantified why the current topology dead-ends: a 400,000-chip machine on a complete global tier would need 12,499 optical ports per group against 40 available; (5) OCP stood up a dedicated Optical Circuit Switching subproject with an April 2026 white paper, historically a ~18-month leading indicator for merchant volume. Read Opus as an explicit BEAR case for high-radix electrical switch ASICs at the rail layer \u2014 23x power is not a rounding error, and the disclosed >$400m OCS backlog says buyers already agree.",
  "implication_chain": "MoE all-to-all bursts and long-context prefill push east-west traffic past what high-radix electrical switching can serve at acceptable power and cost, especially across buildings (measured up to 30x latency vs intra-rack) -> topology moves to optical circuit switching at the rail/pod layer plus co-packaged optics at the package -> demand for OCS engines (MEMS/beam-steering), high-radix optical switch systems, tunable and high-power lasers, EMLs and CPO light sources, and the photonic test methodology to qualify them -> every one of those lasers needs an indium phosphide substrate, where global production is concentrated in a very small number of hands and is currently capacity-constrained. The second-order pick is the substrate and the laser, not the switch box.",
  "evidence": [
   {
    "claim": "SIGCOMM 2026 best paper co-winner: 'Lambda-Lambda: A Programming Language for Silicon Photonics' (Cornell, Rachee Singh's group). Proceedings DOI 10.1145/3789240, ISBN 979-8-4007-2467-1.",
    "source": "ACM SIGCOMM 2026, Colorado Convention Center, Denver",
    "url": "https://dl.acm.org/doi/10.1145/3789240.3829151",
    "date": "2026-08-17"
   },
   {
    "claim": "'Opus: Photonic Rail-Optimized Fabric in ML Datacenters' \u2014 replaces high-radix electrical switches in rail-optimized fabrics with optical circuit switches; >23x network power reduction and 4x cost saving, validated on a physical OCS testbed and on Perlmutter up to 2,048 GPUs. DOI 10.1145/3789240.3829187.",
    "source": "SIGCOMM 2026 / arXiv preprint",
    "url": "https://arxiv.org/abs/2602.12521",
    "date": "2026-08-17"
   },
   {
    "claim": "SIGCOMM 2026 dedicated session 9 to 'Optical & Photonic Fabrics', session 8 to 'Scale-Up Fabrics', sessions 3 and 5 to collective communication and in-network aggregation. Optical/photonic is 4% of 200 indexed entries at a venue where it was previously incidental.",
    "source": "SIGCOMM 2026 program",
    "url": "https://conferences.sigcomm.org/sigcomm/2026/program/papers/",
    "date": "2026-08-17"
   },
   {
    "claim": "'Connecting 100K+ GPUs: Building the Communication Stack for Large-Scale LLM Training' \u2014 multi-building topologies show up to 30x latency increase vs intra-rack, with MoE all-to-all bursts as the dominant congestion source. DOI 10.1145/3789240.3829152.",
    "source": "SIGCOMM 2026",
    "url": "http://minlanyu.seas.harvard.edu/writeup/sigcomm26.pdf",
    "date": "2026-08-17"
   },
   {
    "claim": "Shiftfly: a 400,000-chip machine on a Boardfly-style complete global tier would need 12,499 optical ports per group against 40 available \u2014 you must either stack hierarchy levels (4 chip hops each) or change the topology.",
    "source": "arXiv 2608.00897v1, cs.AR",
    "url": "https://arxiv.org/abs/2608.00897",
    "date": "2026-08-01"
   },
   {
    "claim": "Two photonics-for-inference papers dated Sep 1 2026: 'Scaling Inference Prefill with High-Radix Photonic Interconnects' (2609.01821v1) quantifies 3D-integrated photonics for the prefill phase across 1K/128K/1M-context MoE runs; 'Design and Physical Constraints of Synthetic-Frequency Photonic Switching Fabrics' (2609.01130v1). The justification has shifted from training to inference.",
    "source": "arXiv cs.AR",
    "url": "https://arxiv.org/abs/2609.01821",
    "date": "2026-09-01"
   },
   {
    "claim": "Open Compute Project announced a dedicated Optical Circuit Switching subproject with an April 2026 white paper.",
    "source": "Open Compute Project",
    "url": "https://www.opencompute.org/blog/the-open-compute-project-announces-new-optical-circuit-switching-ocs-project",
    "date": "2026-04-01"
   },
   {
    "claim": "Commercial validation of the academic case: an R300 optical circuit switch demonstrated at OFC 2026 with OCS backlog already above $400m; separately NVIDIA invested $4bn across two co-packaged-optics suppliers in March 2026.",
    "source": "Lumentum IR / SiliconANGLE",
    "url": "https://siliconangle.com/2026/03/02/nvidia-invests-4b-co-packaged-optics-suppliers-lumentum-coherent/",
    "date": "2026-03-02"
   },
   {
    "claim": "Rack-level OCS for scale-up AI infrastructure demonstrated jointly by a merchant-silicon vendor and an OCS maker at OFC 2026 (Mar 17-19, Los Angeles) \u2014 the switch, not the transceiver, is the scarce part.",
    "source": "Marvell IR",
    "url": "https://investor.marvell.com/news-events/press-releases/detail/1015/marvell-and-lumentum-to-demonstrate-optical-circuit-switching-for-next-generation-ai-scale-up-infrastructure",
    "date": "2026-03-17"
   },
   {
    "claim": "The bottleneck under the bottleneck: indium phosphide is the substrate for the EMLs and CPO lasers every photonic-fabric paper assumes. One producer holds ~60-70% of global InP substrate production; Q2 2026 InP revenue of $30.7m was an all-time quarterly high, backlog passed $100m in Q1 2026 (from >$60m in Q4 2025), and $632.5m was raised to expand InP capacity and develop 6-inch InP.",
    "source": "Company filings / Yahoo Finance summary and SEC exhibit",
    "url": "https://www.sec.gov/Archives/edgar/data/0001051627/000143774926014204/ex_906119.htm",
    "date": "2026-08-01"
   },
   {
    "claim": "Adjacent optical demand pool: 16 satellite/NTN-tagged SIGCOMM entries including 'Enabling Space Datacenter Connectivity via Satellite Constellations' (DOI 10.1145/3789240.3827590); cumulative laser-communication-terminal revenue forecast at $12.9bn through 2035 with LEO constellations >99% of demand, terminal units going 10,791 (2025) to 19,484 (2030), fiber lasers the largest share.",
    "source": "Novaspace / MarketsandMarkets",
    "url": "https://nova.space/press-release/space-based-optical-communications-becomes-a-12-9b-strategic-market/",
    "date": "2026-07-01"
   },
   {
    "claim": "Independent press-side confirmation that the physical layer is the live question: optical/laser cooling moving out of the lab toward actual semiconductors, and datacenters in orbit treated as a serious siting option.",
    "source": "CACM News (Samuel Greengard; Esther Shein)",
    "url": "https://cacm.acm.org/news/cooling-at-the-speed-of-light/",
    "date": "2026-06-08"
   }
  ],
  "candidate_categories": [
   "Optical circuit switch engines: MEMS, beam-steering, wavelength-selective switch makers",
   "Datacenter optical transceiver and co-packaged-optics module vendors",
   "Indium phosphide and compound-semiconductor substrate producers",
   "High-power, narrow-linewidth and multi-wavelength laser suppliers (EML, DFB, frequency comb)",
   "Photonic integrated circuit foundries, silicon-photonics EDA and photonic wafer test",
   "Optical test and measurement instrumentation",
   "Free-space laser communication terminal makers (inter-satellite and inter-datacenter)",
   "Precision optics, optomechanics and thermal-tuning components for photonic packaging"
  ]
 },
 {
  "key": "grid-gate-and-equipment-rule",
  "name": "Power becomes the permit \u2014 demand-response written into the scheduler, and a new federal rule written over the hardware",
  "description": "Two mechanisms converged inside the same fortnight. In software, interconnection capacity is now granted conditionally on demand response, and hyperscalers have started shipping production systems that modulate fleet power from single racks up to regional grid events \u2014 exploiting the fact that memory-bound decode holds throughput far below nominal GPU frequency while prefill does not. In hardware, EO 14420 declared a national emergency over bulk-power equipment at 69kV and above, with DOE authorised to impose monitoring, isolation, replacement or removal on ALREADY-INSTALLED equipment. That retrofit clause is the underpriced part: it converts a procurement restriction into a replacement-capex and monitoring-services cycle, with two hard dates.",
  "new_vs_background": "BACKGROUND: the 2023-2025 datacenter power crunch, transformer lead times, and generic ESG water commentary. NEW IN 60 DAYS: (1) EO 14420 signed Aug 26 2026 and published in the Federal Register Aug 31 2026 under IEEPA \u2014 covering transformers, inverters, battery storage, industrial control systems AND their software, firmware, maintenance and remote-access capability \u2014 with DOE implementing rules due ~Dec 24 2026 (120 days) and FAR revision recommendations ~Feb 22 2027 (180 days), and explicit authority over installed equipment; (2) Azure published Slasher (arXiv Aug 26 2026), a PRODUCTION system for modulating datacenter power from single racks to regional multi-datacenter grid events, alongside PowerSlider (Aug 22) whose abstract states plainly that 'grid operators condition new capacity on demand response, imposing time-varying power caps'; (3) a five-agency advisory (NSA, CISA, FBI, DOE, EPA) on Aug 19 2026 warned of active targeting of internet-exposed Siemens S7 PLCs using AI-GENERATED exploitation scripts, concentrated in energy, water and critical manufacturing \u2014 the exact justification narrative behind the EO; (4) CRS water figures plus 60+ state datacenter-water bills, including a South Carolina proposal requiring zero net water withdrawal AND zero net wastewater discharge, converting cooling from an operating cost into a siting permit condition; (5) the Ecolab/CoolIT $4.75bn acquisition CLOSED Jul 2 2026 \u2014 a water-treatment incumbent buying the thing that cannibalises its own per-gallon annuity. ISCA reinforced the same axis with a 'Beyond the AI Energy Wall' keynote and papers on spatial power management (PowerWeave, Power Sloshing, Lit Silicon).",
  "implication_chain": "Grid interconnection is now granted conditionally on demand-response commitments -> hyperscalers write fleet power-modulation software and exploit prefill/decode phase asymmetry to sell flexibility for queue position -> the binding constraint moves to physical equipment (transformers at 128-week and GSUs at 144-week lead times, ~80% of US large power transformers imported) -> a federal rule now both blocks foreign-origin bulk-power equipment above 69kV and may force monitoring or replacement of the installed base -> demand lands on grain-oriented electrical steel (one domestic producer covering ~one-fifth of demand), domestic transformer and switchgear capacity, high-voltage diagnostics and condition-monitoring instruments and services (the direct read on the retrofit clause), domestic-content BESS and inverters, behind-the-meter generation, gas turbines and their single-source hot-section castings, closed-loop and waterless cooling that removes the water-permit objection, and vertical power delivery silicon at the die. CAVEAT to carry: one trade source argues the real transformer constraint is a ~15,000-person hand-coil-winding workforce rather than steel \u2014 single low-tier source, uncorroborated, but it cuts against a pure steel-chokepoint story.",
  "evidence": [
   {
    "claim": "EO 14420 declares a national emergency to secure the US bulk-power system under IEEPA, covering equipment at 69kV and above \u2014 explicitly transformers, inverters, battery storage systems, industrial control systems \u2014 plus software, firmware, digital service, maintenance service and remote-access capability.",
    "source": "Federal Register",
    "url": "https://www.federalregister.gov/documents/2026/08/31/2026-17843/declaring-a-national-emergency-to-secure-the-united-states-bulk-power-system",
    "date": "2026-08-31"
   },
   {
    "claim": "Two hard dates: DOE implementing rules by ~Dec 24 2026 (120 days) and FAR revision recommendations by ~Feb 22 2027 (180 days). Critically, DOE is authorised to impose conditions on ALREADY-INSTALLED equipment \u2014 'monitoring, isolation, replacement or removal'.",
    "source": "Holland & Knight client alert",
    "url": "https://www.hklaw.com/en/insights/publications/2026/09/executive-order-declares-national-emergency-to-secure-us",
    "date": "2026-09-01"
   },
   {
    "claim": "Supply is already the binding constraint the rule lands on: power transformers at 128-week and generator step-up units at 144-week lead times (Wood Mackenzie Q2 2025), high-capacity units quoted up to four years, mid-2026 orders delivering 2029; roughly 80% of US large power transformers are imported. New domestic plants come online 2027 \u2014 i.e. after the DOE rule bites.",
    "source": "pv magazine USA",
    "url": "https://pv-magazine-usa.com/2026/05/11/u-s-transformer-market-faces-severe-supply-constraints-as-lead-times-extend-to-four-years/",
    "date": "2026-05-11"
   },
   {
    "claim": "Grain-oriented electrical steel: a single US producer covers roughly one-fifth of domestic demand; GOES prices doubled 2020-2024 and imports of GOES transformer cores quadrupled 2018-2025.",
    "source": "Breakthrough Journal",
    "url": "https://www.breakthroughjournal.org/p/america-makes-the-wrong-steel-for",
    "date": "2026-01-01"
   },
   {
    "claim": "China supplies 80%+ of certain grid equipment including lithium-ion cells \u2014 the exposure the inverter and BESS coverage attacks. Industry reaction is cost- and schedule-risk framed: NEMA said there is 'a need for a lot more clarity'.",
    "source": "Utility Dive",
    "url": "https://www.utilitydive.com/news/trump-declares-emergency-moves-to-block-some-foreign-made-equipment-from-g/828959/",
    "date": "2026-08-27"
   },
   {
    "claim": "PowerSlider: 'grid operators condition new capacity on demand response, imposing time-varying power caps.' Exploits phase asymmetry \u2014 prefill throughput falls near-linearly with GPU frequency, but memory-bound decode holds throughput down to 0.57x nominal.",
    "source": "arXiv 2608.21719v1, cs.DC",
    "url": "https://arxiv.org/abs/2608.21719",
    "date": "2026-08-22"
   },
   {
    "claim": "Slasher: Azure's PRODUCTION system for power flexibility in cloud datacenters, modulating from single racks to regional multi-datacenter grid events. Part of a 6-paper cluster including PowerScale (2607.25650v1, 07-28) on geo-distributed federated datacenter power.",
    "source": "arXiv 2608.26021v1, cs.DC",
    "url": "https://arxiv.org/abs/2608.26021",
    "date": "2026-08-26"
   },
   {
    "claim": "ISCA 2026 keynote 'Beyond the AI Energy Wall' (Babak Falsafi), plus Power Sloshing in Compound Servers, PowerGrad, PowerWeave (OS-level spatial power management), Lit Silicon (thermal coupling across GPUs) and Prometheus (optimised cooling infrastructure). Power/thermal/carbon is 6% of indexed ISCA entries.",
    "source": "ISCA 2026 program, Raleigh NC",
    "url": "https://iscaconf.org/isca2026/program/",
    "date": "2026-06-27"
   },
   {
    "claim": "NSA, CISA, FBI, DOE and EPA jointly warned that actors are actively targeting internet-exposed Siemens S7-200/300/400/1200/1500 PLCs using AI-GENERATED exploitation scripts, concentrated in critical manufacturing, energy, water and wastewater, chemical and food/agriculture \u2014 which the agencies call an evolution that lowers the barrier to ICS attacks.",
    "source": "The Register / Industrial Cyber",
    "url": "https://www.theregister.com/security/2026/08/19/not_a_theoretical_risk_feds_warn_as_attackers_use_ai_made_code_to_hack_critical_infrastructure_controllers/5289960",
    "date": "2026-08-19"
   },
   {
    "claim": "US datacenter water use went from 5.6bn gallons (2014) to ~17bn (2023), projected 60-110bn by 2030, with 97% drawn from municipal utilities.",
    "source": "The Register, on a Congressional Research Service report",
    "url": "https://www.theregister.com/on-prem/2026/08/24/us-datacenters-tripled-their-water-footprint-in-10-years/5291564",
    "date": "2026-08-24"
   },
   {
    "claim": "More than 60 bills addressing datacenter water were introduced in 2025-26; a South Carolina proposal would require zero net water withdrawal AND zero net wastewater discharge \u2014 converting closed-loop cooling from a preference into a permit condition.",
    "source": "Schneider Electric datacenter blog",
    "url": "https://blog.se.com/datacenter/2026/08/11/closed-loop-cooling-data-center-strategies-for-the-new-wave-of-u-s-state-water-rules/",
    "date": "2026-08-11"
   },
   {
    "claim": "A ~$4.75bn liquid-cooling acquisition by a water-treatment incumbent CLOSED Jul 2 2026, with the acquired business expected to do ~$550m of sales over the following 12 months and the datacenter segment guided to >=20% annual growth. The strategic read: buying the technology that shrinks your own per-gallon annuity.",
    "source": "Ecolab IR / Data Center Dynamics",
    "url": "https://www.datacenterdynamics.com/en/news/ecolab-to-pay-475bn-for-liquid-cooling-specialist-coolit/",
    "date": "2026-07-02"
   },
   {
    "claim": "Generation is sold out ahead of the datacenters: 116 GW of gas turbine capacity under contract at Q2 2026 (53 GW firm backlog + 63 GW slot reservations), up from 100 GW a quarter earlier, mostly sold out through 2030. Downstream, one supplier holds >50% global share in industrial gas turbine blades with IGT revenue +38% in Q2 2026 and new capacity not arriving until 2028-2030.",
    "source": "SEC 8-K / Argus Media",
    "url": "https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000147/gevpressrelease2q26.htm",
    "date": "2026-07-23"
   },
   {
    "claim": "One-third of data centers intend to be fully off-grid by 2030, per a 2026 operator survey \u2014 the demand signal for behind-the-meter generation.",
    "source": "Bloom Energy 2026 Data Center Power Report",
    "url": "https://www.bloomenergy.com/wp-content/uploads/2026-power-report.pdf",
    "date": "2026-06-01"
   },
   {
    "claim": "Direct read on the retrofit clause: utility HV test and diagnostics orders +30% to $113.3m in FQ3 2026, with condition-monitoring orders +67% year over year on large HV cable monitoring \u2014 the exact product category DOE would mandate for legacy foreign equipment it chooses to monitor rather than rip out.",
    "source": "ESCO Technologies FQ3 2026 results",
    "url": "https://investor.escotechnologies.com/news-releases/news-release-details/esco-reports-third-quarter-fiscal-2026-results",
    "date": "2026-08-01"
   }
  ],
  "candidate_categories": [
   "Grain-oriented electrical steel and transformer core producers",
   "Power transformer and medium/high-voltage switchgear makers with disclosed North American capacity additions",
   "High-voltage test, diagnostics and asset condition-monitoring instruments and services for utilities",
   "Domestic-content battery energy storage integrators and grid-scale inverter manufacturers",
   "Behind-the-meter generation: fuel cells, reciprocating engines, on-site gas gensets",
   "Gas turbine hot-section castings, single-crystal blades and thermal barrier coatings",
   "Datacenter liquid cooling: CDUs, cold plates, high-capacity chillers, waterless two-phase and closed-loop systems",
   "Vertical / point-of-load power delivery modules and 800VDC conversion silicon",
   "OT and ICS security, industrial network monitoring and PLC-layer asset inventory",
   "Electrical construction and utility EPC contractors with interconnection backlog disclosure"
  ]
 },
 {
  "key": "dram-integrity-procurement",
  "name": "Memory integrity becomes a procurement spec: Rowhammer walks past ECC, and the shipped mitigation is now the attack surface",
  "description": "ECC was the settled answer to DRAM read disturbance. Within this window it stopped being one. GPUThor defeats NVIDIA ECC on GDDR6 with a bit-flip rate three to four orders of magnitude above prior work and cuts time-to-exploitable-page-table-flip from ~22 hours to ~1.1 minutes \u2014 completing inside a single job allocation on a shared cluster. The researchers' stated remedy is not a patch but silicon: stronger multi-bit ECC plus in-DRAM Refresh Management and Per Row Activation Counting in future parts. Meanwhile PRAC itself carries a 7-20% performance tax and JENGA shows its alert-back-off protocol breaks real-time predictability. ISCA gave its best paper to cross-layer ECC co-design in the same quarter.",
  "new_vs_background": "BACKGROUND: Rowhammer is a decade old and 'ECC mitigates it' was the received answer; PRAC has been a JEDEC talking point since 2024. NEW IN 60 DAYS: (1) GPUThor (University of Toronto, Aug 2026) produces 72,000-377,000 bit flips per GB \u2014 4,548x to 23,597x the prior GPUHammer rate \u2014 defeats NVIDIA ECC on Ampere-class workstation GPUs, has NO patch, and names a silicon-level remedy (multi-bit ECC + RFM + PRAC in future GPUs); (2) JENGA (arXiv Sep 1 2026) inverts the problem \u2014 the counter-based COUNTERMEASURE is now the attack surface, because alert-back-off stalls break real-time predictability; (3) ISCA 2026 (Jun 27 - Jul 1) awarded one of two best papers to Cerberus, a cross-layer ECC co-design, ran a full Rowhammer/ColumnDisturb session including CPU-to-GPU bitflip propagation, and carried an industry-track paper on deploying a production Rowhammer defense in cloud SoCs; (4) CACM published a production-oriented study overturning traditional assumptions about the causes and fixes of CPU silent data corruption (Jul 31 2026); (5) SIGCOMM added datacenter-scale end-to-end bitflip detection and localisation (Aug 2026). Four independent venues, one quarter, all pointing at memory integrity as an architecture and procurement problem rather than a security footnote.",
  "implication_chain": "DRAM read disturbance now defeats the ECC that was supposed to answer it, and does so within a single job on a shared GPU -> the remedy the researchers name is silicon, not firmware: multi-bit ECC plus in-DRAM RFM and PRAC -> PRAC costs roughly 7% average and up to 20% peak performance on benign workloads, and its alert-back-off breaks real-time guarantees -> buyers need interface silicon and IP that claw the tax back, and a procurement preference emerges for memory generations that implement PRAC/RFM (a refresh pull-forward, not just a security upgrade) -> demand for DDR5 RDIMM/MRDIMM chipsets and memory-interface IP, hardware root-of-trust and security IP cores, more per-die counter area to screen and therefore more test insertions per stack, reliability-focused post-silicon validation, and a product-mix argument for single-tenant / bare-metal GPU capacity over multi-tenant. HONEST CAVEAT: the test-capex leg is INFERENCE. The primary sources establish the silicon remedy and the performance tax; they do not state a test-equipment demand number.",
  "evidence": [
   {
    "claim": "GPUThor defeats NVIDIA ECC on Ampere-class workstation GPUs with GDDR6 (RTX A4000/A4500/A5000/A6000), producing 72,000-377,000 bit flips per GB \u2014 4,548x to 23,597x GPUHammer's rate \u2014 and cutting time-to-exploitable-page-table-flip from ~21.9 hours to ~1.1 minutes. No patch exists. Researchers state a complete fix requires stronger multi-bit ECC and in-DRAM defenses (Refresh Management and Per Row Activation Counting) in FUTURE GPUs \u2014 i.e. a silicon respin, not a firmware update. The attack can complete within a single job allocation on a shared GPU cluster.",
    "source": "BleepingComputer / The Hacker News, on University of Toronto research (third in a series after GPUHammer, USENIX Security 2025, and GPUBreach, IEEE S&P 2026)",
    "url": "https://www.bleepingcomputer.com/news/security/new-gputhor-attack-defeats-nvidia-ecc-protection-for-root-access/",
    "date": "2026-08-01"
   },
   {
    "claim": "ISCA 2026 best paper (one of two): 'Cerberus: Cross-Layer ECC Co-Design for Robust and Efficient Memory Protection' \u2014 the first best-paper win by a Korean institution at ISCA. Reliability/ECC/bitflips is ~6% of indexed ISCA entries, alongside a full Rowhammer/ColumnDisturb session (5 papers including CPU-to-GPU bit-flip propagation), HBM-CASO on coordinating system-level and on-die ECC, and an industry-track paper 'From Lab to Fleet: Building and Deploying a Practical Rowhammer Defense in Cloud SoCs'.",
    "source": "Newswise / ISCA 2026 program",
    "url": "https://www.newswise.com/articles/skku-wins-korea-s-first-ever-best-paper-award-at-isca-2026-the-olympics-of-ai-semiconductors",
    "date": "2026-07-01"
   },
   {
    "claim": "JENGA: exploiting counter-based Rowhammer countermeasures to break real-time predictability \u2014 the shipped mitigation is now the attack surface, because PRAC's Alert Back-Off protocol introduces stalls.",
    "source": "arXiv 2609.01077v1, cs.CR/cs.AR",
    "url": "https://arxiv.org/abs/2609.01077",
    "date": "2026-09-01"
   },
   {
    "claim": "Published analysis puts PRAC's benign-workload overhead at ~7% average and up to 20% \u2014 a measurable performance tax on the mandated mitigation, which creates demand for silicon that recovers it.",
    "source": "Semiconductor Engineering",
    "url": "https://semiengineering.com/analyses-of-the-on-dram-die-read-disturbance-mitigation-method-per-row-activation-counting/",
    "date": "2026-01-01"
   },
   {
    "claim": "Supporting arXiv cluster: 'From Fleet to Lab: Revisiting the Security and Complexity of Industrial Rowhammer Mitigation' (2608.26072v1, 08-26); 'Demystifying DRAM Read Disturbance: Bridging Experimental Characterization and Device-Level Modeling of RowHammer and RowPress' (2607.28233v1, 07-30); 'ROBBIN: Rowhammer-Based Backdoor Injection during Inference' (2608.23774v1, 08-24) \u2014 a Rowhammer attack whose payload is a model backdoor.",
    "source": "arXiv cs.CR / cs.AR",
    "url": "https://arxiv.org/abs/2608.26072",
    "date": "2026-08-26"
   },
   {
    "claim": "CACM Research: 'Revisiting CPU Silent Data Corruptions in Modern Datacenters' \u2014 a production-oriented view of CPU SDCs that challenges traditional assumptions about causes and fixes.",
    "source": "Shaobu Wang & Guangyan Zhang, Communications of the ACM",
    "url": "https://cacm.acm.org/research/revisiting-cpu-silent-data-corruptions-in-modern-datacenters/",
    "date": "2026-07-31"
   },
   {
    "claim": "SIGCOMM 2026 carried 'Detection and Localization of End-to-end Bitflip Errors in Data Centers' \u2014 the same problem surfacing at fleet-network scale, at a venue that does not normally publish memory-reliability work.",
    "source": "ACM SIGCOMM 2026 program",
    "url": "https://conferences.sigcomm.org/sigcomm/2026/program/papers/",
    "date": "2026-08-17"
   },
   {
    "claim": "Where the recovery silicon sits: the DDR5 server RDIMM chipset layer \u2014 RCD06 at 9600 MT/s with PMIC and SPD hub \u2014 is exactly where on-die ECC, per-row counters and host-side alert handling meet. Q1 2026 product revenue $88m, +15% YoY.",
    "source": "Rambus IR",
    "url": "https://investor.rambus.com/press-releases/press-release-details/2026/Rambus-Enables-Next-Generation-AI-and-Data-Center-Platforms-with-DDR5-9600-Server-RDIMM-Chipset/default.aspx",
    "date": "2026-04-01"
   },
   {
    "claim": "Adjacent hardware-security procurement pressure from the same window: H.R. 3447 (Chip Security Act) would require every covered advanced AI chip exported from the US to carry an embedded location-verification mechanism, imposed by Commerce within 180 days of enactment; the House Foreign Affairs Committee advanced it Mar 26 2026. That is a mandated on-die attestation/root-of-trust design-in.",
    "source": "Congress.gov",
    "url": "https://www.congress.gov/bill/119th-congress/house-bill/3447/text",
    "date": "2026-03-26"
   },
   {
    "claim": "Test-side context (inference, not stated by the primary sources): known-good-die test for advanced HBM is already a shipping product line, FY2025 was a record across all indicators with net sales +44.7%, and memory test units are ramping 3,000 to 5,000 in 2026. Per-row counters mean more DRAM die area to screen.",
    "source": "RCR Wireless",
    "url": "https://www.rcrwireless.com/20260130/test-measurement/advantest-rises-with-the-ai-tide",
    "date": "2026-01-30"
   }
  ],
  "candidate_categories": [
   "Memory interface chipsets (RCD/MRDIMM register clock drivers, PMIC, SPD hub) and memory-interface IP licensors",
   "Hardware root-of-trust, secure boot and security IP cores including PQC-capable variants",
   "Automated test equipment, memory handlers, known-good-die probe and burn-in",
   "Reliability, functional-safety and post-silicon validation EDA",
   "Server OEMs/ODMs and hosting providers positioned on single-tenant or bare-metal GPU capacity",
   "DRAM manufacturers shipping PRAC/RFM-compliant DDR5 and HBM generations (non-US listings included)",
   "Confidential-computing-capable host CPU vendors (TEE pairing for GPU confidential compute)"
  ]
 },
 {
  "key": "neutral-atom-optics-supply",
  "name": "Neutral-atom quantum stops being physics and becomes throughput engineering \u2014 and the bottleneck is optics, not qubits",
  "description": "The character of the neutral-atom literature changed in this window. The papers are no longer about whether the modality works; they are about defect-free register assembly, atom reload rates, circuit repetition frequency, decoder-aware atom-loss handling and compiler toolchains \u2014 the vocabulary of manufacturing throughput. Every one of those numbers is bounded by optics: acousto-optic deflectors that sort atoms, high-NA objectives, and multi-wavelength laser power. In parallel, computer architecture venues have absorbed quantum error correction as their own problem. The investable expression is component suppliers to all modalities, and there is a specific screening trap that will corrupt any list built from 2025 descriptions.",
  "new_vs_background": "BACKGROUND: quantum funding headlines, qubit-count records, and modality debates have been continuous for five years and are mostly not investable. NEW IN 60 DAYS: (1) the arXiv corpus (54 neutral-atom papers in 45 days) shifted to engineering-throughput results \u2014 efficient assembly of a DEFECT-FREE 1024-qubit register (Aug 12), a hundred-hertz circuit iteration rate in a REUSABLE array (Aug 17), decoder-aware risk deposition for atom loss (Aug 18), and three compilation/architecture co-design papers in three weeks; (2) ISCA 2026 carried 12 quantum papers across 3 sessions on decoders, syndrome compression at 4K, magic-state distillation and lattice-surgery scheduling, plus a Fred Chong / Jay Gambetta keynote on architecting hybrid quantum-classical systems \u2014 QEC is now a computer-architecture problem; (3) DAC 2026 put John Martinis (Qolab, 2025 Nobel laureate) on the keynote stage at a chip-design conference; (4) NSF announced $290M across 8 institutes on Aug 25 2026; (5) CACM ran three modality articles by one author in three months (photonic Aug 25, silicon superconducting Aug 5, trapped ion Jul 15). TWO TRAPS TO CARRY FORWARD: the obvious cryogenics name COMPLETED the sale of its dilution-refrigerator division in January 2026, so it is no longer the cryo play; and the NSF number is ~$28-37m per institute over five years \u2014 a signal, not a revenue event, against fridges that cost $1-5m each. Also a genuine negative: a real-time QEC decoder for a MegaQuOp machine was demonstrated on a SINGLE CPU (Aug 25), which undercuts an FPGA/ASIC decoder thesis.",
  "implication_chain": "Neutral-atom papers moved from physics demonstration to throughput engineering (defect-free 1024-atom registers, 100 Hz reusable-array repetition, atom-loss-aware decoders, 3D compilers) -> scaling those specific numbers is bounded by optics and lasers rather than by qubit physics: acousto-optic deflectors to rearrange atoms, high-NA objectives, multi-wavelength and high-power laser sources, ultra-high vacuum, vibration isolation, and precision motion; the competing superconducting modality is instead bounded by cryogenic characterisation and helium-3 supply -> demand accrues to precision-optics, laser and instrumentation suppliers, and to cryogenic probe/test equipment, NOT to the quantum computing companies, most of which are private or pre-revenue -> the single most specific link found in the scans is an acousto-optic deflector part number cited BY NAME in the Nature papers describing the 3,000- and 6,100-qubit record systems, from a sub-GBP-250m-cap supplier with few qualified alternates.",
  "evidence": [
   {
    "claim": "Efficient assembly of a defect-free quantum register of 1024 neutral-atom qubits \u2014 array assembly as a yield/throughput problem.",
    "source": "arXiv 2608.12021v1, quant-ph",
    "url": "https://arxiv.org/abs/2608.12021",
    "date": "2026-08-12"
   },
   {
    "claim": "Hundred-hertz quantum circuit iteration rate in a REUSABLE neutral-atom array \u2014 repetition rate and atom reuse, i.e. duty cycle engineering rather than proof of concept.",
    "source": "arXiv 2608.16815v1, quant-ph",
    "url": "https://arxiv.org/abs/2608.16815",
    "date": "2026-08-17"
   },
   {
    "claim": "Toolchain maturity in the same three weeks: compiler framework for 3D neutral-atom computers (2608.01316v1, 08-02), hardware-aware compilation of bivariate bicycle codes (2608.17023v1, 08-17), architecture/compilation co-design for high-rate quantum product codes (2608.20164v1, 08-20), decoder-aware risk deposition for atom loss (2608.17913v1, 08-18). 54 neutral-atom papers in the 45-day window.",
    "source": "arXiv quant-ph",
    "url": "https://arxiv.org/abs/2608.20164",
    "date": "2026-08-20"
   },
   {
    "claim": "The named bottleneck component: acousto-optic deflectors performing the atom rearrangement, with a specific part (AODF 4085) cited by name in the Nature papers describing the 3,000- and 6,100-qubit record systems. A ~GBP 200m-cap supplier with few qualified alternates.",
    "source": "Gooch & Housego",
    "url": "https://gandh.com/news-and-resources/g-and-h-acousto-optic-deflectors-in-nature-papers",
    "date": "2026-01-01"
   },
   {
    "claim": "ISCA 2026 carried 12 quantum papers across 3 sessions (decoders, syndrome compression at 4K, magic-state distillation, lattice surgery scheduling) \u2014 ~5% of indexed entries \u2014 plus a keynote by Fred Chong and Jay Gambetta, 'Architecting Hybrid Quantum-Classical Computing for Scale and Fault Tolerance'.",
    "source": "ISCA 2026 program, Raleigh NC, Jun 27 - Jul 1 2026",
    "url": "https://iscaconf.org/isca2026/program/",
    "date": "2026-06-27"
   },
   {
    "claim": "DAC 2026 (63rd, Long Beach, Jul 26-29) keynote by John Martinis of Qolab, 2025 Nobel laureate in Physics \u2014 quantum hardware addressed to a chip-design audience.",
    "source": "Design Automation Conference",
    "url": "https://www.dac.com/2026",
    "date": "2026-07-26"
   },
   {
    "claim": "CACM ran three modality articles by one author in three months: photonic qubits naming Xanadu and PsiQuantum and noting light-based qubits avoid the cryogenic cooling other modalities need (Aug 25); silicon superconducting staking a claim (Aug 5); trapped ions scaling question (Jul 15).",
    "source": "Mark Halper, CACM News",
    "url": "https://cacm.acm.org/news/making-qubits-with-photons/",
    "date": "2026-08-25"
   },
   {
    "claim": "NSF announced $290M across eight research institutes \u2014 but that is ~$28-37m each over five years across ~36 universities. A signal, not a revenue event: do not size positions off the headline.",
    "source": "National Science Foundation",
    "url": "https://www.nsf.gov/news/eight-nsf-research-institutes-propel-us-quantum-science-290m",
    "date": "2026-08-25"
   },
   {
    "claim": "SCREENING TRAP: Oxford Instruments COMPLETED the sale of NanoScience \u2014 its dilution refrigerator business, ~GBP 59m FY25 revenue \u2014 to Quantum Design International for GBP 60m in January 2026. It is no longer the quantum cryogenics play, and any list built from 2025 descriptions will get this wrong.",
    "source": "Oxford Instruments",
    "url": "https://www.oxinst.com/news/sale-of-oxford-instruments%E2%80%99-quantum-business,-nanoscience/",
    "date": "2026-01-01"
   },
   {
    "claim": "The cryogenic chokepoint is now entirely private: Bluefors, Oxford Instruments and Leiden Cryogenics were together ~70% of the dilution-refrigerator market at $1-5m per system with 6-12 month lead times. The consumable is worse than the capital equipment \u2014 helium-3 at $1,900-2,600/L from decaying tritium stockpiles, with ~$500m of binding purchase agreements held by a private company and a DARPA call for cooling that eliminates He-3 entirely.",
    "source": "The Quantum Insider / postquantum.com supply-chain guide",
    "url": "https://thequantuminsider.com/2026/07/20/interlune-produces-pure-helium-3-from-domestic-helium-using-novel-cryogenic-technology/",
    "date": "2026-07-20"
   },
   {
    "claim": "Listed cryogenic characterisation exposure: an IQ3000 cryogenic prober, qubit-prescreening cryostats, a Boulder cryo test service lab, and a benchtop dilution refrigerator (Flatiron) launched March 2026; record Q2 2026 revenue $258.2m. Caveat: quantum is a small slice against ~$747m probe cards.",
    "source": "FormFactor",
    "url": "https://www.formfactor.com/press-release/formfactor-introduces-automated-cryogenic-system-to-accelerate-quantum-computing-development/",
    "date": "2026-03-01"
   },
   {
    "claim": "Quantum-grade lasers are dominated by TOPTICA, Exail, Menlo Systems and M Squared \u2014 all private European \u2014 but two of them sit inside one listed Japanese photonics parent, which is the non-obvious listed route into neutral-atom and trapped-ion laser supply.",
    "source": "postquantum.com neutral-atom ecosystem survey",
    "url": "https://postquantum.com/quantum-ecosystem/neutral-atom-quantum-ecosystem/",
    "date": "2026-01-01"
   },
   {
    "claim": "NEGATIVE evidence worth carrying: a real-time QEC decoder for a MegaQuOp machine was demonstrated on a SINGLE CPU, which undercuts an FPGA/ASIC decoder investment thesis. The demand is in cryogenics, optics and control electronics, not decoders.",
    "source": "arXiv 2608.25027, quant-ph",
    "url": "https://arxiv.org/abs/2608.25027",
    "date": "2026-08-25"
   }
  ],
  "candidate_categories": [
   "Acousto-optic deflectors and modulators, and precision optomechanics",
   "Scientific and industrial laser makers: narrow-linewidth, multi-wavelength, high-power, frequency comb",
   "Listed photonics parents that own quantum-grade laser or comb subsidiaries (non-US listings)",
   "Cryogenic probe stations, cryostats and cryocoolers (including diversified industrials with pulse-tube cooler lines)",
   "RF/microwave signal generation, arbitrary waveform and readout instrumentation for qubit control",
   "Ultra-high-vacuum systems, vibration isolation and precision motion stages",
   "High-NA objectives, custom optics and optical coatings",
   "Listed neutral-atom and photonic quantum pure plays including recent SPAC listings (treat as the direct expression, not a recommendation)"
  ]
 }
]

## Shortlist

# DISCOVERY SHORTLIST — 2026-09-03

**Screen:** FCNA (Fiqh Council of North America, fatwa 2024-10-27). Interest-bearing loans <30% of spot market value; interest-bearing deposits <30%; unlawful income <5% of revenue; common shares only; no derivatives/margin. **No averaging window** — the denominator is spot market value, so every headroom figure below is a share price, not a balance-sheet fact.

**Mandate assumption governing every ranking.** The run was told to assume a hypothetical book concentrated in a single macro factor — the AI-capex factor every theme above sits on. If a book is concentrated in one factor, rank toward what it does not already own rather than toward absolute quality; every ranking below is weighted that way. **Recompute this for your own book before reading the rankings** — they are not transferable.

---

## 0. THE FINDING THAT MATTERS MOST

Read the verdict column against the theme column and a pattern falls out that is more important than any single name:

**The screen is systematically deleting the diversifiers.** This is the most important structural finding in
the run, and it generalises to any faith- or ESG-based exclusion screen:

Of 17 candidates, the two with the least AI-capex correlation both FAILED — and failed for reasons structurally characteristic of non-AI industrials:

- **ESCO Technologies (ESE)** — utility transformer diagnostics, the best non-AI franchise in the set, financially pristine (debt 1.2%, deposits 1.1%). Fails on **activity**: Aerospace & Defense is 49.3% of nine-month revenue, including VACCO missile/satellite propulsion and Globe Composite Virginia- and Columbia-class submarine content ([Q3 FY26 results, 2026-08-06](https://www.globenewswire.com/news-release/2026/08/06/3340789/0/en/ESCO-Reports-Third-Quarter-Fiscal-2026-Results.html)).
- **Worthington Steel (WS)** — electrical steel laminations and transformer cores, genuinely uncorrelated to semis. Fails on **leverage**: $1.4B of new financing (7.750% senior secured notes + Term Loan B) for the Klöckner acquisition takes pro forma debt to ~76-87% of a $1.84B market cap ([8-K, 2026-06](https://www.sec.gov/Archives/edgar/data/0001968487/000119312526253821/d435492d8k.htm)).

Non-AI industrials are more levered and more defence-adjacent than semiconductor companies. That is not a coincidence — it is a structural feature of the screen, and it means **a screened book's concentration problem is partly manufactured by the halal filter, not only by stock selection.** Every future discovery run should be explicitly mandated to hunt outside technology and outside US/European industrials (healthcare services, consumer staples, materials, non-bank real assets), because this run produced **zero** candidates outside tech and industrials.

Second finding: of the 10 names that passed, only **three** are meaningfully non-AI-capex (AMSC, HPS.A, FLNC) — and all three are in the same electrical-grid theme. Buying all three gives a book *grid* concentration, not diversification. Size accordingly.

---

## 1. THEME TABLE

| # | Theme | Evidence strength | Candidates expressing it |
|---|---|---|---|
| **1** | **Stacked-memory known-good-die test** — probe/test priced off *layer count and pin count*, not wafer count. HBM4 doubles pin count; the HBF spec published at FMS 2026 defines 8-hi/16-hi NAND stacks to 512GB carrying a UCIe PHY, creating a **second** stacked format needing the same tooling on NAND wafer volumes ([SK hynix, 2026-08-04](https://news.skhynix.com/en/hbf-at-fms-2026/)) | **STRONG mechanism / WEAK primary sourcing.** Techwing's ~100% cube-prober share is Korean trade press, not a filing. FormFactor's *disclosed* driver is verbatim "high-bandwidth memory (HBM) designs utilized in generative artificial intelligence" — not layer count, not HBF | **089030** Techwing, **FORM** FormFactor |
| **2** | **Disaggregated / tiered memory** — CXL Type-3 pools, MRDIMM 12800, DDR5 RCD/PMIC/SPD chipsets. Content per module rises independent of server units | **STRONG.** CXL compliance is a documented pass/fail event, not a claim; RCD is a three-supplier oligopoly (Montage, Rambus, Renesas); Frost & Sullivan models SPD $150m (2024) → $1.2bn (2033), 32.3% CAGR. **Weakness:** no issuer breaks out CXL revenue, and Rambus guides MRDIMM's meaningful ramp to **2027** | **PENG** Penguin/SMART Modular, **RMBS** Rambus, **688123** Giantec |
| **3** | **CPO / optical interconnect supply chain** — InP substrate → MOCVD epitaxy → laser/PIC → active alignment → optical circuit switch | **STRONGEST in the set.** Named-customer orders, not roadmaps: Lumentum multiple G10-AsP orders for InP lasers for AI networks ([2026-05-20](https://www.semiconductor-today.com/news_items/2026/may/aixtron-200526.shtml)); Nokia and SMART Photonics likewise; AXT InP backlog >$100m; HUBER+SUHNER hyperscaler OCS multi-year agreement ([ad-hoc, 2025-07-30](https://www.hubersuhner.com/en/newsroom/company-news/news-ad-hoc-news/hubersuhner-receives-major-orders-for-polatis-optical-circuit-switches)); santec [PICAlign, 2026-01-16](https://inst.santec.com/news/pic-align-architecture-announcement). Academic anchor: Opus, SIGCOMM 2026, DOI 10.1145/3789240.3829187 | **6777** santec, **AIXA** AIXTRON, **HUBN** HUBER+SUHNER, **AXTI** AXT, **SIVE** Sivers |
| **4** | **Bulk-power-system origin rules (EO 14420) + interconnection gating** — the retrofit clause lets DOE impose conditions on *already-installed* foreign equipment; reactive-power studies, not transformers, gate interconnection queue clearance | **STRONG instrument / UNTESTED implementation.** Two hard dates: DOE rules ~2026-12-24, FAR recommendations ~2027-02-22. **No rule text exists yet** — this is an option on rulemaking, and I will not pretend otherwise. Order books are already inflecting ahead of it (Doble orders +30%; HPS backlog +96.9%) | **ESE** (FAIL), **HPS.A** Hammond, **AMSC**, **WS** (FAIL), **FLNC** Fluence |
| **5** | **Memory integrity → hardware root of trust** — a RowHammer-class primitive gives arbitrary writes; stored-key RoT is reachable, PUF-derived key is not; PRAC/RFM as a procurement line item | **WEAKEST.** Excellent academic base (RAMPART [arXiv:2310.16354](https://arxiv.org/abs/2310.16354), authored by Rambus; ISCA 2026 "From Lab to Fleet"; Cerberus best paper; GPUThor) and **zero corporate confirmation**. No issuer has disclosed a PRAC/RFM-driven order. The prior analyst flagged FormFactor's inclusion here as "the weakest link in my chain" — correct, and I am carrying that flag forward rather than laundering it | **RMBS**, **3529** eMemory, **LSCC** Lattice, **FORM** (inference only) |

Theme 5 is the one most likely to be a narrative rather than a catalyst. It should not on its own be the reason to buy anything; it is a free option attached to names bought on Themes 1-3.

---

## 2. CANDIDATE TABLE

### PASSED THE HALAL SCREEN (10 names)

| Ticker | Name | Mkt cap | Theme | Exposure | Verdict | Headroom (binding constraint) | Rev growth | Net cash/debt | Why unpriced |
|---|---|---|---|---|---|---|---|---|---|
| **AIXA** | AIXTRON SE (Xetra) | $4.7B | 3 | G10-AsP MOCVD — "tool of record" for InP laser epitaxy; opto = 54% of H1 equipment rev, **~75% of Q2 order intake** | **PASS** | Deposits 20.3% (9.7pp) — binding. Debt 0.1%, unlawful **0.17% verified in Note 8** (EUR 943k on EUR 556.552m) | H1 EUR 174.5m **-30%**; Q2 EUR 115.1m vs Q1 EUR 59.4m **(+94% seq)** | Net cash; **no bank liabilities** per audited FY2025 AR | Modelled off the SiC/GaN power-semi trough. Mix inverted underneath; backlog EUR 457m vs EUR 258m is read as cyclical rebound, not structural InP build |
| **6777** | santec Holdings (TSE **Standard**) | $1.48B | 3 | TSL-570 Type U >+25dBm CPO light source **and** PICAlign active alignment (<0.1dB in ~1.5s, 6-DoF) — sells both the source and the production tool | **PASS** | Cleanest in set. Debt 1.2% (28.8pp), deposits 7.0% (23pp), unlawful ≤2.0% **upper bound** (entire non-op line counted as interest) | FY3/26 rev JPY 31.507bn **+31.1%**, OP +39.0%, NI +51.3% | Net cash JPY 12.64bn; equity ratio 71.2% | TSE **Standard** (second board) + classified as "optical measuring instruments and OCT" — sits in a bucket with medical imaging. 33% op margin at 24x while what it supplies trades 40-300x |
| **RMBS** | Rambus Inc. | $9.19B | 2 + 5 | 1 of 3 JEDEC-qualified RCD suppliers; full MRDIMM 12800 chipset; memory-controller IP where RFM lands; authored RAMPART | **PASS-PURIFY** | **Unlawful income 3.67% (1.3pp) — binding and drifting.** Debt 0.54%, deposits 8.98% | Q2 rev $207.385m **+20.4%**, product +21.9%; H1 +14.4% | **Zero borrowings**, net cash $824.9m | MRDIMM guided to 2027 → read as "ramp slipped," stock **-51%** to $84.72 vs $174.10 high. Street models product rev as DDR5 attach × server units — a *volume* story, not a *content* story |
| **FORM** | FormFactor, Inc. | $7.54B | 1 + 5 | DRAM probe cards **$84.999m = 32.9% of Q2 rev, +49.0% YoY** (up from 29.1% share); HBM probe cards +>50% H1/H1; Smart Matrix at a 2nd HBM customer | **PASS-PURIFY** | Best US balance sheet. Debt **0.40% (29.6pp)** — cannot break on a drawdown. Deposits 4.58%, unlawful ~1.4% (computed, not read off the 10-Q) | TTM $902.23m **+18.0%**; two consecutive record quarters | Net **cash** $315.73m | ~40% de-rate ($96.58 vs $160.27) on "probe cards are cyclical semicap." That frame prices off wafer starts; the thesis prices off stack height and PHY speed |
| **PENG** | Penguin Solutions (SMART Modular) | $2.44B | 2 | CXL NV-CMM E3.S 2T **passed CXL compliance Jan 2026**; CMM-E3S 128GB on the Integrators List. Integrated Memory 57.5% of Q3 rev, +111.4% | **PASS** | Deposits 19.6% (10.4pp) and debt 18.2% (11.8pp) — both moderate. Unlawful ~1.1% computed | Q3 FY26 $478.7m **+47.7%**; but Q2 was **+1%** | ~net-flat (~$3m net debt) | Fwd P/E **15.0** vs AI-memory at 25-40x. Classified as an HPC integrator with a legacy LED-signage arm; module resale optics. 2029 converts sit in *current* liabilities |
| **3529** | eMemory Technology (TPEx) | $5.63B | 5 | PUFrt — quantum-tunnelling PUF root of trust. Key regenerated from device physics, never stored where it can be hammered. Positioned as hardware anchor for OCP **Caliptra** | **PASS-PURIFY** | Wide. Debt 0.008%, deposits 2.37%, unlawful 1.42% (FY2024 audited NT$54.59m on NT$3,849.05m) | Q2 NT$1,096.6m +17.1% YoY but **+0.2% QoQ**; licensing +12.8% QoQ, royalty -6.4% | Net cash ~NT$4.11B | Covered as an embedded-NVM royalty compounder. PUF is 10.9% of revenue and appears only in the earnings deck |
| **LSCC** | Lattice Semiconductor | **$16.17B** | 5 | Mach-NX / MachXO5D-NX secure control FPGAs, NIST SP800-193 PFR, **>80% attach rate on shipping server platforms**; + AMI Tektagon firmware RoT (closed 2026-07-27, ~$1.65B) | **PASS** | Debt 5.96% pro forma the **$925m term draw** (24pp), deposits 1.07%, unlawful 0.32% | Q2 $201.079M **+62.2%** — fastest in set | Flipped to **net debt ~$825-850m** inside the quarter | Priced on an FPGA cycle recovery + AMI software TAM. Not priced: PFR moving from nice-to-have to an RFQ line item on a part already designed into >80% of platforms |
| **AMSC** | American Superconductor | $1.38B | 4 | D-VAR STATCOM / VVO + NEPSI capacitor banks — reactive compensation. **The interconnection study is what a large load clears, not the transformer.** Grid = 81% of revenue | **PASS-PURIFY** | Best in set. Debt **0%** (30pp) — *Comtrafo local borrowings unverified*. Deposits 11.1%, unlawful ~1.7% **estimated** | Q1 FY26 $94.1M **+30%**; FY to Mar-26 $299.2M +34% | Net cash $153.1M = 11% of cap | **-39% over 12 months while growing 30%.** Discounts margin mix-down and Inox concentration — neither touches the interconnection-gating argument |
| **HPS.A** | Hammond Power Solutions (TSX) | $1.95B | 4 | Dry-type/cast-resin/custom transformers + power quality, **North American plants** — the right side of the origin test. Backlog **+96.9% YoY**, data centre named as driver | **PASS** | Debt **~19% pro forma AEG** (11pp) vs 3.6% reported — recheck on the Q3 balance sheet. Deposits 1.3%, unlawful <0.5% est. | Q2 C$324.8M **+44.7%**; H1 +38.5% | Net debt C$36m → **C$400m+ pro forma** | 11.9M shares, dual-class family control, no US index — US power money can't own it. And its product sits **below** the 69kV threshold so it screens as out of scope, while every 69kV+ interconnection lands on a stack of it |
| **FLNC** | Fluence Energy | $1.95B | 4 | Largest US-domiciled non-Chinese grid-storage integrator; shipping **domestic-content** systems since Sep 2025 (TN cells, UT modules); owns the controls layer the EO also reaches | **PASS-PURIFY** | **Thinnest. Debt 20.5% (9.5pp) — breaks at $7.22/share vs $10.56 spot, a 32% drawdown, with no borrowing.** Deposits 18.7%, unlawful ~0.5% est. | Q3 FY26 $649.8M +7.9%; **FY26 guide CUT ~$400M** | ~$35m net debt; $863m liquidity | Regulatory tailwind and an execution failure landed the same fortnight; only the failure is in the price. **$6.4B backlog** (3.3× market cap) at 0.7× sales |

### BORDERLINE (3 names) — real exposure, unresolvable screen

| Ticker | Name | Mkt cap | Why BORDERLINE |
|---|---|---|---|
| **089030** | Techwing (KOSDAQ) | $1.19B | **Debt 22.8% with only 7.2pp of headroom, and rising** — KRW 252.8bn (FY24) → KRW 376.7bn (Q1-26) against a stock up 29%. A ~24% drawdown breaks the screen with no change in the business. Separately the 1.0% unlawful-income figure is an **upper-bound estimate**; the primary DART/KIND half-year filing (2026-08-13) could not be retrieved to name the 이자수익 line. Also loss-making: TTM net income KRW -11.7bn. Two unresolved gates. |
| **688123** | Giantec Semiconductor (STAR) | $2.9B | **Unlawful income unresolved.** H1 shows 财务费用 as a net *expense* (~CNY 5m), FX-distorted, so gross interest income is netted away and invisible. Chinese issuers routinely park cash in 结构性存款 / 理财产品 whose return books to 投资收益, not 利息收入 — the true ratio could be ~1% or above 5%. Requires the full H1 PDF. **And the entry is bad regardless**: on annualised core (扣非) earnings of ~CNY 190m the stock is >100x while growing 4.7%; Montage grows 33.7% at 73x. Report it, watch it, do not buy it here. |
| **HUBN** | HUBER+SUHNER (SIX) | $3.8B | All three **financial** ratios pass with huge room (debt ~0%, deposits 4.8%, unlawful ~0.3%). Fails to clear on **activity**: management called aerospace & defence the **largest vertical within Industry** (~⅓ of group) with "very strong dynamics," and gave no split. Narrow reading (cables/connectors, not munitions) = PASS; strict reading counting A&D end-market revenue = plainly above any 5% tolerance. **Needs an IR request to resolve.** Genuinely frustrating, because Polatis is the only merchant OCS you can buy on a public market. |

### FAILED (4 names)

| Ticker | Name | Fail reason |
|---|---|---|
| **AXTI** | AXT, Inc. | **Unlawful income 9.9%** (Q2: interest income $4.728m on $47.589m revenue) and **6.5%** for H1 — both above the 5% limit. The capital raise funding the InP expansion is exactly what breaks it, and Q2 only captured a *partial* quarter of the $748.848m. Also worth noting: Preferred Stock Series A outstanding (883,000 shares) — the capital structure is not single-class even though AXTI common satisfies the test. **Re-entry watch:** reverts to PASS if 2027 revenue reaches ~$400m with cash drawn to ~$200m (interest → ~2% of revenue). |
| **SIVE** | Sivers Semiconductors | **Activity.** Wireless is ~73% of revenue and sells mmWave beamformer ICs into US defence — a strategic development contract from a leading US defense contractor (2026-01-15), revenue timing driven by "US defense budget approval delays," and renewed CHIPS Act funding for the **"EW Star" electronic-warfare** programme. EW beamformers are weapons-system components far above any 5% tolerance. All three financial ratios pass, which is the reverse of AXT and worth recording. Independently uninvestable: **-7.55% gross margin at ~27× sales**, and the theme-relevant Photonics segment *shrank 32%*. |
| **ESE** | ESCO Technologies | **Activity.** A&D = 49.3% of nine-month revenue: VACCO (defense missile systems, satellite propulsion) and Globe Composite (Virginia-/Columbia-class submarine content incl. missile hatch gaskets, LAB acoustic panels). Not curable by purification; no way to isolate the Doble stake. **This is the one judgment call in the batch** — a reading of FCNA that excludes only weapons-platform primes and not component suppliers flips ESE to a clean PASS with the best headroom of any name here (debt 1.2%, deposits 1.1%). Worth putting to a scholar, because ESE is the single best *diversifier* in the entire candidate set. |
| **WS** | Worthington Steel | **Leverage.** $256.8m disclosed at 31-May-26 (14% of cap), then $700m of 7.750% senior secured notes + a $700m Term Loan B for Klöckner. Pro forma ~$1.4-1.6B against a $1.84B cap = **~76-87%**, i.e. 46+ points above the limit. Not marginal. |

---

## 3. RANKED SHORTLIST — TOP 10

Ranked on **(merit × diversification value)**, because the mandate assumes a book concentrated in a single factor. A better business that adds AI-capex ranks below a good business that does not.

---

### 1. AMSC — American Superconductor · $1.38B · **SATELLITE** · **DIVERSIFIES AWAY**

**Thesis.** Everyone in the AI-power trade is buying transformers and switchgear — the things a data centre visibly consumes. What actually gates a large load getting onto the grid is not whether a transformer exists; it is whether the reactive-power and voltage-stability interconnection study clears. D-VAR STATCOM and NEPSI metal-enclosed capacitor banks are what make it clear. AMSC sells the study's answer, which is why Grid is 81% of revenue ($76.3M of $94.1M in the quarter to 2026-06-30) and why total backlog exceeds $400M against $320.9M of TTM revenue. It has also extended into the hardware chokepoint itself (Comtrafo, Brazilian transformers, Dec 2025; NWL/Megatran, US power conversion, Aug 2024). It is a domestic manufacturer under a rule that penalises foreign origin.

**The two numbers.** (a) **Gross margin 26.3% vs 33.8% a year ago, -750bp** — the entire bull case is that this is Comtrafo/NWL hardware *mix*, not pricing, and it must stabilise and then climb; this is the number that decides the thesis. (b) **12-month backlog >$300M against $320.9M TTM revenue** — roughly 94% of the next year is already booked, which converts "growth forecast" into "delivery schedule."

**Hidden catalyst and why it is not priced.** The stock is **down ~39% over twelve months while revenue grew 30% and 34%**. The market is discounting two specific things — the margin step-down from mixing lower-margin acquired hardware into a formerly instrument-like business, and the Inox Wind concentration (15% customer) that makes AMSC read as a wind-electronics supplier. Neither touches the actual mechanism. *Why it stays unpriced:* reactive compensation has no analyst constituency. It is a power-systems-engineering fact that lives in interconnection studies, not in the SIC code, and four analysts cover the stock. There is no one whose job it is to notice.

**Kill condition.** Gross margin below 24% for two consecutive quarters (proves it is pricing, not mix), **or** Grid orders below $80M in a quarter, **or** the Q2 10-Q reveals material Comtrafo borrowings taking debt above ~10% of market cap.

**Peers:** the large-cap grid-equipment incumbents — all benefit from electrification; this name is far smaller, growing faster, at 4.3× sales.

**Verification gap to close before sizing:** unlawful income 1.7% is an **estimate**, not a disclosed line; and no debt line appeared in the summary release, but Comtrafo may carry Brazilian local borrowings. Pull the 10-Q balance sheet.

---

### 2. AIXTRON (AIXA) — $4.7B · **CORE** · **PARTIALLY DIVERSIFIES**

**Thesis.** You do not have to pick which laser maker wins the CPO build-out — Lumentum, Coherent, SMART Photonics, or an AXT customer — because they all buy the same reactor. AIXTRON's G10-AsP is the tool of record for InP laser epitaxy, and the customer names are on the record: Lumentum placed **multiple** G10-AsP orders explicitly for InP lasers and detectors for AI networks ([2026-05-20](https://www.semiconductor-today.com/news_items/2026/may/aixtron-200526.shtml)); Nokia took one for next-gen photonics; SMART Photonics, the merchant InP PIC foundry, bought one to scale production. The platform's in-situ clean is what enables the multi-step regrowth PICs require, and it supports the 100mm→150mm InP wafer transition that has to happen before CPO light-source volumes are economic. It is a two-vendor market.

**The two numbers.** (a) **Order backlog EUR 457m vs EUR 258m at end-2025** — that is the 2027 revenue base, and it nearly doubled in two quarters. (b) **Optoelectronics ≈75% of Q2 order intake against 54% of H1 equipment revenue** — the forward mix tells you the trailing mix is already stale; Q2 intake was EUR 215m, +81% sequentially.

**Hidden catalyst and why it is not priced.** The sell-side models AIXTRON off the SiC/GaN power-electronics capex cycle, which was soft all through H1 2026 and dragged reported revenue **down 30% YoY**. That is what the trailing numbers show, and the trailing multiple (78× P/E) is trough earnings. The mix inverted underneath. *Why it stays unpriced:* the EUR 457m backlog is being read as a **cyclical power-semi rebound**, which is the thing every AIXTRON model has been waiting for since 2024 — so the number confirms the existing frame rather than breaking it. The 2027 revenue base implied by an *optical* backlog is in no consensus model.

**Kill condition.** Optoelectronics falls below 50% of order intake for two consecutive quarters, **or** backlog declines sequentially, **or** FY2026 lands below the EUR 530m low end of guidance (which would say the Q2 EUR 115.1m was a pull-forward, not a ramp).

**Peers:** the other MOCVD and deposition-tool makers. This name's advantage is a second cycle (power semis) genuinely uncorrelated to AI.

**Why it partially diversifies.** Roughly 46% of equipment revenue is still SiC/GaN power semiconductors serving EV and industrial end markets, currently in a trough. That is a *second* cycle inside one ticker, and it is the closest thing to non-AI exposure available in Themes 1-3. Its screen is also the best-verified in the set: I am relying on the audited FY2025 annual report stating "AIXTRON had no bank liabilities as of December 31, 2025 and December 31, 2024," and Note 8 disclosing interest income of **EUR 943 thousand** — 0.17% of revenue. (Note: stockanalysis.com reports EUR 351.72m of "total debt" for AIXTRON; that is an **aggregation artifact** corresponding to no borrowing in the audited accounts. Do not let a screener overrule the filing.)

**Watch item:** deposits at 20.3% leaves 9.7pp — a ~32% share-price fall breaks it. Mitigant: EUR 197.5m of the EUR 816.17m cash is customer **advance payments** that will be spent building tools, and the AR states the group "only receives a minor amount of interest income," confirming most of the balance is not in interest-bearing deposits.

---

### 3. santec Holdings (6777) — $1.48B · **CORE** · **ADDS TO the AI-capex bet**

**Thesis.** The best business in this entire candidate set, at the lowest multiple relative to its own quality. santec sells at two nodes of the CPO chain simultaneously and both are disclosed: the TSL-570 Type U ultra-high-power tunable laser (>+25 dBm / 300 mW continuous at 1300-1320 nm), positioned explicitly against optical-loss challenges in AI-driven CPO architectures, order intake opened 2026-02-01; and **PICAlign** with Aerotech and SENKO ([2026-01-16](https://inst.santec.com/news/pic-align-architecture-announcement)) — multichannel active alignment claiming <0.1 dB of optimum in ~1.5 seconds across 6 degrees of freedom, against modules needing >100 alignment operations each. Alignment throughput is the binding constraint on CPO *manufacturing*, distinct from CPO *design*. Every CPO line that gets built buys the light source and the alignment/test stack; santec sells both.

**The two numbers.** (a) **Operating margin 32.7%, with operating profit +39.0% against revenue +31.1%** — ~150bp of operating leverage *while launching two new product lines*, which is unusual and says the incremental products are accretive, not dilutive. (b) **P/E 24.4 against LandMark Optoelectronics at ~296× earnings** one layer over in the same chain, and AIXTRON at 78×. santec earns a higher operating margin than either.

**Hidden catalyst and why it is not priced.** It is listed on **TSE Standard**, not Prime — the second-tier board, where foreign institutional coverage is close to nil and most global screens simply do not reach. Its industry classification is "optical measuring instruments and OCT systems," which buckets it with medical imaging and industrial metrology. *Why it stays unpriced:* this is a **venue-and-classification** discount, which is a weaker form of hidden than a mechanism discount — it is fixed by a Prime uplisting or a single foreign analyst initiating, not by the business proving anything. I am ranking it third rather than first for that reason, and because it is up 145% over 52 weeks so it is not undiscovered, merely mis-shelved.

**Kill condition.** FY3/2027 operating margin falls below 28% (the guide implies ~32.4%), **or** the company fails to disclose *any* CPO-attributable revenue in the FY3/2027 report — if PICAlign and the TSL-570 are still invisible in the segment data a full year after launch, they are not selling.

**Peers:** larger photonics-test and optical-subsystem vendors — this is the same bet at a small-cap Japanese discount.

**Screen note.** Cleanest in the set: debt 1.2% (28.8pp), deposits 7.0% (23pp — the stock would fall ~77% before breaking), unlawful income ≤2.0% where the 2.0% is a **deliberate upper bound** using the *entire* non-operating line (ordinary profit JPY 10.958bn less operating JPY 10.325bn = JPY 633m) as if all of it were interest, which it is not.

---

### 4. RMBS — Rambus Inc. · $9.19B · **CORE** · **ADDS TO the AI-capex bet**

**Thesis.** The only listed company sitting on two of this report's themes at once, and it is one of just **three** JEDEC-qualified RCD suppliers on earth (Montage, Rambus, Renesas). It ships the full MRDIMM 12800 chipset — MRCD, MDB ×10, PMIC, SPD hub, two temperature sensors — which carries structurally higher silicon content per module than an RDIMM. Separately it licenses the DDR5/HBM controller IP where **RFM is implemented**, because RFM is a memory-controller-side mechanism, and it *authored* the server RowHammer mitigation architecture ([RAMPART, arXiv:2310.16354](https://arxiv.org/abs/2310.16354), Woo, Elsasser, Hamburg et al., all Rambus). Data centre and AI is >75% of combined chip and silicon-IP revenue.

**The two numbers.** (a) **Interest-and-other income $14.211m on $387.574m of H1 revenue = 3.67% against FCNA's 5% limit.** This is a *screen* number, not a valuation number, and it is the binding constraint on owning the name at all. Cash compounds at ~$85-100m of operating cash flow per quarter, so absent buybacks the ratio drifts toward 5%. The $100m accelerated repurchase started August 2026 works in the screen's favour. **Re-screen this every quarter, not annually.** (b) **Product revenue $99.154m = 47.8% of Q2 revenue, +21.9% YoY, guided to become the majority line in Q3** — the company is changing character from a royalty house to a chip company, and blended gross margin holding flat at 79.8% while product share rises is *margin expansion within the chip line*.

**Hidden catalyst and why it is not priced.** Management guided MRDIMM to a minimal Q4-2026 contribution with the meaningful ramp in 2027. The market read that as "the ramp slipped" and took the stock to **$84.72 against a $174.10 high — a 51% drawdown on a business printing record revenue.** *Why it stays unpriced:* the street models product revenue as **DDR5 attach rate × server unit growth** — a volume story. It does not model a *content/spec* change, in which the module generation refreshes for a **security** reason rather than a bandwidth reason. And no model I can find cross-multiplies Rambus's two legs: the same procurement decision (memory integrity as an RFQ line item) bids for both the interface chipset and the root-of-trust IP, and Rambus is the only listed vendor selling both. The segments are modelled additively, never as one correlated demand event.

**Kill condition.** Loss of a JEDEC RCD qualification or visible share loss to Montage in Gen5, **or** MRDIMM slipping *again* past 2027 in the Q4 guide, **or** — the screen kill — unlawful income printing above 5.0% in any quarter, which forces an exit regardless of the thesis.

**Peers:** the other two RCD suppliers (Montage, Renesas) and the DRAM makers themselves. This is the way to own the RCD oligopoly without owning the DRAM cycle.

---

### 5. HPS.A — Hammond Power Solutions · $1.95B · **SATELLITE** · **DIVERSIFIES AWAY**

**Thesis.** Dry-type, cast-resin and custom transformers plus power-quality products, manufactured in Guelph, Walkerton, Granby, Monterrey and the US — North American capacity, on the correct side of the EO 14420 origin test. Backlog **+96.9% YoY**, with data centre build-outs named as the primary driver ([Q2 2026, 2026-07-30](https://www.globenewswire.com/news-release/2026/07/30/3336509/0/en/hammond-power-solutions-reports-second-quarter-2026-financial-results.html)). Closed AEG Power Solutions on 2026-06-29 (~C$326M of 2025 revenue, five plants), extending from transformers into power conversion — roughly a 30% pro forma revenue step-up.

**The two numbers.** (a) **Backlog +96.9% YoY** against sales +44.7% — the backlog is growing twice as fast as revenue, which is the cleanest possible statement that the constraint is capacity, not demand. (b) **Pro forma debt ≈19% of market cap versus 3.6% reported.** The AEG term draw (up to USD $300M term + $150M revolver) eats ~15pp of FCNA headroom and appears on **no printed balance sheet yet**. This is the number that decides whether the name is ownable, and it will first be visible in the Q3 2026 statement.

**Hidden catalyst and why it is not priced.** Two structural reasons, and the second is the interesting one. First, it is an 11.9M-share Canadian small cap with a dual-class family structure and no US index membership — the US power-infrastructure money that bid GEV, ETN and POWL literally cannot own it easily. Second: **its product sits below the 69kV threshold, so it screens as out of scope for the EO entirely.** That is precisely the mispricing. The rule constrains 69kV+ supply, but every megawatt of interconnection that clears at 69kV+ lands downstream on a stack of medium- and low-voltage dry-types, PDU transformers and power-quality kit. *Why it stays unpriced:* nobody models pull-through from a regulation that formally does not cover you. Screens that tag EO-exposed names by voltage class will miss it by construction.

**Kill condition.** Backlog growth decelerating below +30% YoY, **or** the Q3 balance sheet showing pro forma debt above 25% of market cap (only 5pp of headroom left, one drawdown from a forced sale), **or** net earnings continuing to fall on record sales for two more quarters — H1 net income was **-26.9%** against sales +38.5%, which is the single ugliest divergence in the name.

**Peers:** the large US electrical-equipment names a typical power trade would already include — same demand driver, different factor: a family-controlled industrial small cap versus index constituents.

**Diversification note.** Honest caveat: the *demand* driver is data centres, so this is not decorrelated from an AI-capex de-rating. What differs is the **factor** — electrification and industrial capex, a Canadian listing, a controlled float — rather than the semiconductor cycle. That is a genuine improvement for a book concentrated in one factor, but do not mistake it for a hedge.

---

### 6. FORM — FormFactor, Inc. · $7.54B · **CORE** · **ADDS TO the AI-capex bet**

**Thesis.** Probe cards are a **consumable priced off layer count and pin count, not wafer count.** HBM4 doubles pin count and raises layer count; tips wear faster and replacement cycles shorten. FormFactor supplies all top-three HBM makers, reported record DRAM probe card revenue, and has a second major HBM customer adopting Smart Matrix high-speed test. DRAM probe cards were **$84.999m = 32.9% of Q2 2026 revenue, +49.0% YoY**, up from a 29.1% share — content share rising, not just dollars. The second leg: the HBF spec's 8-hi/16-hi NAND stacks carrying a UCIe serial PHY create a **second stacked-memory format** needing the same high-speed known-good-die probe, on NAND wafer volumes that dwarf HBM.

**The two numbers.** (a) **DRAM probe cards 32.9% of revenue, up from 29.1%, growing 49.0% YoY** — mix shift plus growth, the two together. (b) **Debt 0.40% of market cap — 29.6pp of FCNA headroom.** This is the only name in the entire report whose screen cannot break on a share-price drawdown. Against a candidate list where FLNC breaks at -32% and Techwing at -24%, that property is worth paying for.

**Hidden catalyst and why it is not priced.** The stock is $96.58 against a $160.27 high — a **~40% de-rate** on the standard "probe cards are cyclical semicap, the memory cycle will roll" frame. That frame prices probe cards off wafer starts. *Why it stays unpriced:* stack height and PHY speed are set by **architecture**, not by the memory cycle — they do not mean-revert when DRAM prices do. And the HBF leg exists in no 2026 consensus model at all, because the spec was published 2026-08-04.

**Kill condition.** DRAM probe card revenue share falling back below 29% for two quarters, **or** non-GAAP gross margin dropping below 50% (currently 53.3%, at or above the target model), **or** — the falsifier for the second leg — no HBF-related probe card design win disclosed by end-2027.

**Peers:** the other probe-card makers and the memory-ATE vendors — Techwing (#9) is the closest name in this report.

**Honesty flag carried forward.** FormFactor's *disclosed* driver is verbatim "increased demand for high-bandwidth memory (HBM) designs utilized in generative artificial intelligence applications" — **not** layer count, not PRAC, not memory integrity. No primary source connects FormFactor to Theme 5. Buy it on Theme 1, where the mechanism is sound and the disclosure supports it; treat the memory-integrity leg as free optionality you did not pay for.

---

### 7. PENG — Penguin Solutions (SMART Modular) · $2.44B · **SATELLITE** · **ADDS TO the AI-capex bet**

**Thesis.** One of very few merchant suppliers that has actually built **and qualified** CXL Type-3 memory modules — the CMM-E3S 128GB on the CXL Consortium Integrators List (2025), and the [CXL **NV**-CMM E3.S 2T passing CXL compliance testing in January 2026](https://ir.penguinsolutions.com/news/news-details/2026/Penguin-Solutions-SMART-Modular-CXL-NV-CMM-E3-S-2T-Memory-Module-Achieves-CXL-Compliance/default.aspx). The NV (persistent) variant maps to KV-cache parking specifically, not generic capacity expansion. Compliance testing is a documented pass/fail event, which is a materially harder form of evidence than a roadmap slide.

**The two numbers.** (a) **Forward P/E 15.0** against an AI-memory complex at 25-40× — the cheapest forward earnings in the report. (b) **Non-GAAP gross margin 28.1%, DOWN 3.6pp YoY, while revenue grew 47.7%** — rising memory prices pass through revenue and dilute the percentage. This is structural to a module business and is the entire reason for the discount; if it does not stabilise, the multiple is correct and the thesis is not.

**Hidden catalyst and why it is not priced.** The market classifies PENG as an HPC systems integrator plus a legacy LED-signage business, and treats Integrated Memory as commodity module resale riding the DRAM cycle. It is not priced as one of three or four firms on earth that can design, build and pass CXL compliance on a Type-3 module. *Why it stays unpriced:* two technical overhangs keep generalists out — the 2029 convertible notes sit in **current** liabilities (holders can demand conversion and principal must be settled in cash), and the prior quarter grew only **1%** YoY, so the acceleration is exactly one quarter old. Both are legitimate reasons to wait, which is what makes it available.

**Kill condition.** Q4 FY2026 revenue growth falling back below 10% (proving Q3 was a DRAM-price artifact), **or** non-GAAP gross margin below 25%, **or** no disclosed CXL module design win at a named hyperscaler by end-2027.

**Peers:** the memory-die makers and other module houses — this is the module/controller layer rather than the die, which is the less commoditised half.

---

### 8. FLNC — Fluence Energy · $1.95B · **WATCHLIST** (size as an option, not a position) · **DIVERSIFIES AWAY**

**Thesis.** EO 14420 names inverters and battery storage as covered bulk-power equipment, and China supplies 80%+ of certain grid equipment including lithium-ion cells. Fluence is the largest US-domiciled non-Chinese grid-scale storage integrator and has shipped **fully domestic-content systems since September 2025** — US cells (Tennessee, with AESC), modules (Utah), thermal, controls, enclosures. It also owns the controls/software layer (Fluence IQ/Mosaic), which matters because the EO reaches "software, firmware, digital service, maintenance service and remote-access capability," not just steel and cells. If the rule does what it says, Fluence's principal US competitors have a compliance problem and Fluence does not.

**The two numbers.** (a) **Backlog $6.4B against a $1.95B market cap** — 3.3× the equity in booked work, at the highest level in company history, +30% YoY. (b) **The share price at which the FCNA debt ratio breaks: $7.22, versus $10.56 spot.** $400.0M of 2.25% converts against a $1.95B cap is 20.5%; a 32% drawdown breaches the screen without the company borrowing a cent, on a stock that just cut guidance. That is not a valuation risk, it is a *forced-sale* risk, and it is why this is WATCHLIST.

**Hidden catalyst and why it is not priced.** The regulatory tailwind and an operational failure landed in the same fortnight, and only the failure is in the price. GAAP gross margin collapsed to **5.1% from 14.8%**, and FY26 guidance was cut ~$400M at the midpoint on manufacturing delays. The stock trades at **0.7× sales** as a broken-execution story. *Why it stays unpriced:* the market is correctly pricing a 5% gross margin and is not pricing a rule that has not been written. Both facts are true at once. This is the sharpest regulatory read in the batch and the worst business in it.

**Kill condition.** GAAP gross margin below 8% for two more quarters, **or** backlog declining sequentially (which would say the cut was demand, not manufacturing), **or** the share price approaching $8.00, at which point the FCNA debt ratio is within a few percent of breaching and the position must be exited on the screen regardless of the thesis.

**Peers:** the other grid-storage integrators and inverter makers — this is the deep-value, high-risk, regulation-optioned end of the theme.

**Structural note:** FLNC Class A satisfies "common shares only," but note the Up-C structure — Siemens and AES hold Class B units in the operating LLC, so public Class A holders own a minority economic interest in the underlying business.

---

### 9. Techwing (089030, KOSDAQ) — $1.19B · **WATCHLIST** (BORDERLINE — not currently ownable) · **ADDS TO the AI-capex bet**

**Thesis.** The highest-convexity name in the report, and the one you cannot buy today. Techwing invented the "Cube Prober" — the tool that probes a fully stacked 12-hi/16-hi HBM cube for known-good-stack test before it is joined to the base die — and Korean trade press describes effectively 100% share, with **Samsung placing a second production order in 2026** after an initial January 20 order and qualification running at other memory makers ([etoday, 2026](https://www.etoday.co.kr/news/view/2451252)). The legacy business is memory test handlers and burn-in, which is how the market still classifies it. If HBF arrives as a second stacked format, a NAND cube with a serial PHY needs the same class of stacked-die probe.

**The two numbers.** (a) **Debt KRW 376.7bn = 22.8% of market cap, up from KRW 252.8bn at FY2024, leaving 7.2pp of headroom.** A ~24% drawdown breaks the FCNA screen with zero change in the business, and the trend is the wrong way. (b) **Consensus 2026 revenue KRW 369.5bn (+132%) against TTM KRW 184.8bn (-1.6%)** — the entire thesis is the gap between those two numbers, and the company currently reports a **net loss of KRW 11.7bn**.

**Hidden catalyst and why it is not priced.** There is no trailing P/E because there are no trailing earnings; forward P/E is 14.7 against Korean semicap peers at 20-30×. The market is paying handler-company multiples for a franchise priced off **layer count** rather than wafer count — the one variable that rises when stacks go 8-hi → 16-hi and when a second stacked format arrives. *Why it stays unpriced:* the reported P&L is still the pre-ramp company, and there is no filed segment disclosure for cube prober revenue, so the entire re-rating case rests on broker estimates that a screen cannot see.

**Kill condition — and the entry condition.** Do not buy until (i) the DART/KIND half-year filing (2026-08-13) is retrieved and the 이자수익 line confirms unlawful income below 5%, and (ii) debt falls below ~18% of market cap or the equity re-rates enough to restore ≥12pp of headroom. Thesis kill: two more quarters of flat revenue, or any disclosure that a second cube-prober vendor has qualified at SK hynix.

**Peers:** FormFactor (#6) and the other memory-test vendors — the same binary customer-qualification risk.

---

### 10. eMemory Technology (3529, TPEx) — $5.63B · **WATCHLIST** · **ADDS TO the AI-capex bet**

**Thesis.** The structurally correct answer to a memory-integrity failure rather than another crypto accelerator bolted above a compromised memory layer. A RowHammer-class primitive gives an attacker arbitrary memory **writes**; any root of trust whose keys are *stored* is therefore within reach of the same primitive. A PUF-derived key is regenerated from device physics on demand and never exists as stored bits anywhere that can be hammered. Management positions the company as "the hardware anchor for Caliptra Root-of-Trust to secure Chiplets & CXL" — Caliptra being the OCP open-source silicon RoT adopted across hyperscaler and accelerator silicon, which is exactly the fleet the GPUThor and "From Lab to Fleet" work targets.

**The two numbers.** (a) **PUF revenue = 10.9% of total, growing 153.8% YoY** (25.3% of *licensing* revenue, +133.5%) — that is the size of the option and its growth rate, and it is broken out only in the earnings deck, not the headline P&L. (b) **~40× sales and ~70× earnings.** At 10.9% of revenue the PUF line is not yet large enough to carry that multiple on its own; you are paying a full price for the node-migration royalty business and getting the option attached.

**Hidden catalyst and why it is not priced.** eMemory is covered as an embedded-NVM royalty compounder — OTP/MTP IP earning royalties as foundry customers migrate nodes. That is the whole framework. *Why it stays unpriced:* the specific technical argument — stored-key RoT is reachable by a write primitive, PUF-derived keys are not — appears in no sell-side framework, and the line is small enough that most models fold it into "other." Advanced nodes (3nm and below) are already >50% of licensing revenue with several customers in mass production, which converts to royalty later.

**Kill condition.** PUF revenue growth falling below 50% YoY, **or** licensing revenue declining sequentially for two quarters (licensing leads royalty by design in this model, so a licensing decline is next year's royalty disappearing), **or** the multiple failing to compress as PUF scales.

**Peers:** the other silicon root-of-trust and security-IP vendors, including Rambus and Lattice in this report. It monetises advanced-node migration as a royalty on it.

**Verification honesty carried forward.** The cash and debt figures come from a data aggregator citing the latest quarterly filing rather than a parsed TWSE/MOPS statement, and the 1.42% interest figure is **FY2024 audited**, not H1 2026. Taiwan filers commonly also carry "financial assets at amortised cost" (time deposits >3 months) not read line-by-line; even if that doubled the interest-bearing balance, deposits would be ~4.7% against a 30% limit. The margin of safety is wide enough not to change the verdict, but **re-pull MOPS before sizing.** This name is one notch less verified than RMBS, FORM and LSCC.

---

### #11 — the near-miss, and why

**LSCC — Lattice Semiconductor · $16.17B · PASS.** Left out of the top ten for four stacked reasons, any one of which is survivable and all four together are not. (1) It is the **only** candidate above the $15B small-mid line — the least likely place to find something unpriced. (2) **24.84× sales**, the most expensive name here, with a trailing P/E of 452 and EV/EBITDA of 174. (3) The Q2 mix shift is a real red flag: **distributors went 84% → 95% of revenue and Greater China 52% → 67% in one year**, which is as consistent with channel inventory build as with 62% end-demand growth, and the growth line is the whole case. (4) A **direction-of-travel** concern specific to this mandate: Lattice drew **$925M of conventional interest-bearing term debt** on 2026-07-27 to fund AMI. The FCNA ratio test screens the ratio, not the intent, and 5.96% clears comfortably — but a company that paid no riba a quarter ago now does, and forward interest expense will flip the net interest line negative. Today's verdict is a clean pass; the trajectory is worth carrying.

The franchise is genuinely differentiated — silicon RoT (Mach-NX / MachXO5D-NX, NIST SP800-193, >80% attach on shipping server platforms) **plus** firmware RoT (AMI Tektagon) in one vendor is a real procurement position. Revisit on a channel-clearing quarter that shows distributor share reverting toward 85%, or a 30% de-rate.

---

## 4. DIVERSIFIERS — RANKED ON THEIR OWN

A book concentrated in one factor needs these most. Ranked strictly on how much of a second factor they add, then on merit.

| Rank | Name | Factor added | Correlation honesty | Verdict |
|---|---|---|---|---|
| **1** | **AMSC** ($1.38B) | Grid interconnection engineering + wind electronics (19% of revenue, Inox). Regulated-utility capex cycle | The *least* AI-correlated passing name. Data-centre load growth is a demand driver, but the customer is a utility, the product is a reactive-power system, and the cycle is the interconnection queue — not wafer starts. Wind is genuinely orthogonal | **PASS-PURIFY.** Best diversifier available. |
| **2** | **HPS.A** ($1.95B) | Electrification / industrial capex; Canadian small cap; controlled float | Demand *is* AI-correlated (data centre is the named backlog driver). What differs is the factor: currency, listing, family control, industrial cycle. A partial, not a full, diversifier | **PASS**, but recheck debt on the Q3 balance sheet before sizing |
| **3** | **AIXTRON** ($4.7B) | SiC/GaN power semiconductors — EV and industrial, ~46% of equipment revenue, currently in a trough | Two cycles inside one ticker. It is still a semicap company, so it does not leave the sector, but the power-semi leg is uncorrelated to AI and is at a cyclical low, which is the right time to own it | **PASS.** The best "diversifier that is also a top-3 name" |
| **4** | **FLNC** ($1.95B) | Grid-scale storage; utility/IPP demand; regulatory-driven | Backlog is utility and IPP procurement, not hyperscaler capex directly. Genuinely different buyer. But the balance sheet is fragile and the screen breaks at -32% | **PASS-PURIFY**, option-sized only |
| **5** | **santec** ($1.48B) — *partial* | OCT medical imaging + industrial metrology inside the optical instruments segment | Small and undisclosed. Real but not sizeable enough to count as diversification | **PASS** on merit, not on diversification |
| — | **HUBER+SUHNER** ($3.8B) | Railway cable (Transportation) + Industry — roughly two-thirds of group revenue is non-AI | Would be the **second-best diversifier in the report** — a Swiss industrial with an OCS crown jewel — but the A&D activity question is unresolved and unresolvable without IR disclosure | **BORDERLINE.** Send the IR request; do not buy on hope |
| — | **ESCO Technologies** ($6.91B) | Utility diagnostics annuity + RF test — the single best non-AI franchise found | **FAILED on activity** (A&D 49.3%, missile and submarine content). Financially the cleanest name in the batch | **FAIL.** Worth a scholar's opinion, because the reading matters |
| — | **Worthington Steel** ($1.84B) | Steel processing + transformer cores — genuinely non-tech | **FAILED on leverage** (~76-87% pro forma) | **FAIL.** Not close |

**The uncomfortable conclusion.** Three usable diversifiers, all in electrical grid, all correlated to the same data-centre load-growth demand signal. Buying all three would raise a single-factor book's effective factor count only slightly — **it does not fix the problem, it softens it.** **Fixing it requires a discovery run mandated outside technology and outside AI-adjacent industrials entirely.** This run produced zero such candidates because the themes it hunted were all downstream of the same build-out. That is a defect in the mandate, not in the execution.

---

## 5. HALAL FIXED INCOME

### The honest headline

The US retail halal fixed-income market is very thin. There is exactly **one** US-listed sukuk ETF, **two** halal income mutual funds, and **zero** halal money-market funds. Total dedicated AUM across all of them is roughly **$1.05B** — about 0.4% the size of a single conventional bond ETF like BND. Worse for the specific problem: everything available is **USD-denominated emerging-market / Gulf credit**, so it is *not* a Treasury substitute and *not* a flight-to-quality hedge against an AI-capex de-rating.

### Tier 1 — Genuinely investable, US-listed, any brokerage

**SPSK — SP Funds Dow Jones Global Sukuk ETF.** The only US-listed sukuk ETF found.

| | |
|---|---|
| Issuer / adviser | Tidal Investments LLC (adviser); **ShariaPortfolio, Inc.** sub-adviser (PM Naushad Virji) |
| Index | Dow Jones Sukuk Total Return (ex-Reinvestment) Index, S&P DJI |
| Holds | 172 holdings; USD-denominated **investment-grade only**. Index rules: ≥$200M issue size, ≥1yr maturity, ≥BBB-/Baa3. Top: KSA Ijarah Sukuk 4.88% (1.75%), KSA Sukuk 4.27% (1.66%), KSA Sukuk 4.51% (1.63%), Global Sukuk Ventures QPJSC (1.59%), SA Global Sukuk (1.49%). Issuers: Saudi, Qatar, Indonesia, Oman, IsDB |
| Yield | **4.58% 30-day SEC yield** (8/31/26); 4.61% distribution yield; **monthly** distributions (~$0.052/sh) |
| Expense ratio | **0.50%** per the current prospectus (dated 6/5/2026). Third-party sites still quoting 0.55% are **stale** |
| AUM | **$661.7M** (9/3/2026), up ~$312M over 12 months |
| Liquidity | 30-day median bid-ask **0.06%**; ~239k shares/day ≈ **$4.3M/day**; premium/discount ~0.00%; NYSE |
| Duration | Index avg weighted maturity **5.65 years** (2/28/26); 173 constituents across **9 foreign countries** |
| Shariah | Index screened by Thomson Reuters/LSEG per prospectus. Certificate of Sharia Accreditation + Sharia Auditor Report published |
| Buy at | Any broker offering NYSE-listed ETFs — no platform restriction found |

**Governance caveat worth knowing:** the prospectus names Ratings Intelligence Partners and its five-scholar Shariah supervisory board explicitly for the **equity** index (S&P 500 Shariah). For the *sukuk* index it says only "as screened by Thomson Reuters" — **no named scholar board is disclosed in the prospectus for SPSK's index.**

Sources: [sp-funds.com/spsk](https://www.sp-funds.com/spsk/) · [prospectus PDF](https://www.sp-funds.com/wp-content/uploads/spfunds-PRO_2026-06-05.pdf) · [stockanalysis.com/etf/spsk](https://stockanalysis.com/etf/spsk/)

### Tier 2 — Mutual funds (**check platform availability first**)

> **A platform constraint, not a fund quality issue.** Some brokers do not offer mutual funds. Both funds below
> are out of reach on such a platform regardless of their merits — **verify availability before doing the
> analysis, not after.**

**AMAPX / AMIPX — Amana Participation Fund (Saturna Capital).** First non-equity halal income fund in the US (2015).
- **Holds:** sukuk, murabaha, wakala. ≥50% USD, ≤10% any other currency. Up to 25% via a wholly-owned subsidiary
- **Top holdings (6/30/26):** Al Rajhi Sukuk 3.00%, **SAIB Tier 1 Sukuk 2.84%**, Hazine Mustesarligi 2.67%, Equate Sukuk 2.66%, **KFH Tier 1 Sukuk 2.50%**, AerCap Sukuk 2.47%
- **Credit:** AA 1.14 / A 26.58 / BBB 37.28 / **BB 10.62 / B 3.03 / NR 15.83** / cash 5.52. Sector: Financials 41.4%, Government 14.2%
- **Yield:** **2.94% (AMAPX) / 3.18% (AMIPX)** 30-day · **ER 0.82% / 0.59%** · **Duration 3.63 yrs** · **AUM $323.06M** · Turnover 17.19%
- **Minimums:** $100 (AMAPX) / $1,000,000 (AMIPX — waived for IRA/ESA/HSA at Saturna Trust)
- **Returns:** 3.60% 1yr, 3.97% 3yr, **1.48% 5yr**, 2.15% 10yr (AMAPX)
- **Shariah:** No named external board in the prospectus — "Islamic principles" applied by the adviser. Historic NAIT lineage, not a disclosed standing certified board

*It yields ~164bp less than SPSK while charging 32bp more and holding ~29% sub-IG/unrated paper plus perpetual Tier 1 (AT1-equivalent) sukuk that behave like equity in stress. Against SPSK: lower yield, higher fee and weaker credit quality; the trade-off is shorter duration (3.63 vs ~5.65 years).* Sources: [Saturna fact sheet PDF](https://www.saturna.com/sites/saturna.com/files/files/AMAPX-AMIPX-FactSheet.pdf) · [saturna.com](https://www.saturna.com/fund/amana-participation)

**WISEX — Azzad Wise Capital Fund.** Shortest duration of the three; closest thing to a halal short-term bond fund.
- **Holds (12/31/25):** **70.72% sukuk, 16.9% Islamic bank deposits, 2.61% trade finance, 5.21% US dividend stocks** (an equity sleeve inside the "fixed income" fund). 216 securities
- **Profile:** YTM 4.20%, WAC 4.20%, **effective duration 2.10 yrs**, WAM 3.45 yrs
- **Credit:** AA 5.84 / A 34.57 / BBB 32.25 / **HY 19.66 / NR 7.68**
- **ER 0.89% net / 0.95% gross** (waiver through 12/01/2029) · **Min $4,000** · Monthly dividends
- **Returns:** 5.28% 1yr, 4.73% 3yr, 2.51% 5yr, 2.52% 10yr
- **Sub-advised by Federated Hermes** (Ihab Salib, John Polinski, Mohamed Elmi) for the fixed-income sleeve; Azzad manages the equity sleeve
- **Shariah:** No independent multi-scholar board disclosed. The SAI describes the mandate as "**ethical investment restrictions**." Founder/chairman **Bashar Qasem holds the AAOIFI CSAA** designation — internal, not an external board
- **Distribution:** Schwab held ~78% via omnibus as of 9/30/25
- **Caveat:** most recent public fact sheet is **Q4 2025** — ~8 months stale

Sources: [Q4 2025 fact sheet PDF](https://azzadasset.com/wp-content/uploads/2026/01/Fund-Facts_Q4_2025_WISEX.pdf) · [Azzad SAI Nov 2025](https://azzadasset.com/wp-content/uploads/2025/11/Azzad-SAI-November-2025.pdf)

### Tier 3 — Marketed as fixed-income substitute but is not

**KWIN — KraneShares Wahed Alternative Income Index ETF** (launched 11/5/2025). Frequently listed alongside sukuk funds; **it holds no sukuk and no fixed income.**
- **What it actually does:** long non-dividend-paying US equities, and for each position simultaneously **sells a call and buys a put at the same strike** — a synthetic short forward, a delta-neutral collar that locks a fixed return from the option premium spread
- **ER 0.51% · AUM $61.8M · NYSE Arca · Wahed Shariah Alternative Income Index · annual distributions · NAV $25.76 (9/2/26)**
- **Liquidity:** 30-day median bid-ask **0.31%** — 5× wider than SPSK
- **Performance: YTD NAV total return 2.22%** (8/31/26), ~2.7% annualised since inception — **below T-bills**, the benchmark it implicitly targets
- **Shariah:** Wahed's committee = Shariyah Review Bureau (Sheikh Sajid Umar, Sheikh Dr. Aznan Hasan, Sheikh Muhammad Ahmad Sultan)

**Be skeptical.** KraneShares' own copy says it is for investors seeking "alternatives to earning traditional interest." A conversion/box structure that mechanically replicates a fixed return from a riskless-ish position is the economic substance of riba reconstructed out of derivatives. **AAOIFI Standard 20 prohibits conventional options outright, and FCNA's seventh condition explicitly bars options and derivatives** — so this is a non-starter under FCNA's derivatives condition regardless of SRB's sign-off. And on pure finance grounds it earns less than cash while carrying tail, volatility and assignment risk. Sources: [kraneshares.com/kwin](https://kraneshares.com/kwin/) · [wahed.com/shariah](https://www.wahed.com/shariah)

### Halal money market / cash equivalents: **none exist**

There is **no** US-registered Shariah-compliant money market fund. Not from Saturna, SP Funds, Azzad, or Wahed. The structural reason is in Amana's own prospectus: *"Because Islamic principles preclude the use of interest-paying instruments, cash reserves do not earn interest income."*

Halal cash earns **zero by construction.** No halal T-bill, no halal repo, no halal sweep. What actually exists:
- **Devon Bank (Chicago)** — real Shariah board, but only on the *financing* side (murabaha home/commercial financing, 33 states). Its deposit products are conventional interest-bearing money market accounts, savings and CDs. Not a halal cash solution
- **University Islamic Financial** — site offline/unreachable; treat as defunct
- **Wahed "Everyday Shariah Account"** — explicitly a **wrap investment account** managed by Wahed Invest LLC, not a bank account. No FDIC, no stated profit rate, market risk to principal
- **Non-interest-bearing checking** at any bank — the answer most strict investors actually use. 0% nominal, full
  inflation drag, FDIC-insured. **This is also the resolution for an interest-bearing brokerage cash sweep**,
  which many accounts enable by default and which generates exactly the income such a screen excludes.
- **Physical/allocated gold ETFs (SGOL, IAUM)** — the only liquid, US-listed, genuinely low-correlation halal ballast. Broadly accepted under AAOIFI Shariah Standard 57 when fully allocated and physically backed; futures-based gold products are not

### Not accessible to US retail investors — do not go down these roads

| Fund | Detail | Why blocked |
|---|---|---|
| **iShares USD Sukuk UCITS (SKUK)** | IE000929U2U9, TER 0.40%, ~€159M, 219 holdings, 4.84% yield, J.P. Morgan EM Aggregate Sukuk index, quarterly, Ireland | UCITS — no PRIIPs KID for US persons; US brokers won't execute; **PFIC** treatment is punitive |
| **HSBC Global Sukuk UCITS ETF** | IE000I865OW2, **$551.0M**, OCF 0.670%, **YTM 5.26%**, div yield 4.18%, FTSE IdealRatings Sukuk Index, inception 1/18/2023 | Same — UCITS + PFIC |
| Gulf-listed sukuk funds (Emirates NBD, Franklin Templeton GCC) | — | Local-market accounts required |
| **Individual sukuk** | Most global sukuk issue under Rule 144A / Reg S | 144A restricts to QIBs. **This is the real reason retail cannot route around the fund wrapper** |

Sources: [justETF SKUK](https://www.justetf.com/en/etf-profile.html?isin=IE000929U2U9) · [HSBC factsheet](https://mena.assetmanagement.hsbc.com/api/v1/download/document/ie000i865ow2/ae/en/factsheet)

### Two access routes worth knowing

1. **Wahed managed portfolios** get you **AMIPX** (the 0.59% institutional class, normally $1M minimum) inside a conservative allocation at a **$100 minimum** — its "Very Conservative" sleeve is sukuk-focused, one shown allocation being 65% AMIPX. You pay Wahed's wrap on top; worth it only if the 23bp class saving plus the glidepath beats the wrap
2. **SP Funds target-date funds** (SPTAX/SPTBX/SPTCX investor; SPTMX/SPTNX/SPTOX institutional) package the sukuk allocation into a glidepath

### For a book concentrated in one factor

**Sukuk will not hedge an AI-capex factor.** SPSK is 100% foreign issuers across 9 countries, Gulf-sovereign-heavy, ~5.65yr WAM, USD-denominated EM credit. In a risk-off shock that de-rates AI capex, EM/Gulf USD credit spreads widen alongside equities. **Correlation goes to 1 exactly when you need it not to.** It is a *yield* diversifier and a *duration* diversifier — it is not a *crisis* diversifier.

If the goal is genuine structural risk reduction against a heavy single-factor concentration, the options compare as follows:

1. **SPSK** — highest 30-day yield (4.58%) and lowest fee (0.50%) of the US-retail options above, IG-only, 0.06% median spread, no platform restriction found; longest duration (~5.65yr WAM). Treat it as EM credit, not as bonds
2. **WISEX** — if you specifically want ~2.1yr duration and less rate sensitivity, and accept 0.89% plus 19.7% HY plus stale reporting plus a stray equity sleeve
3. **Allocated gold (SGOL / IAUM)** — the only liquid halal asset that actually behaves differently in a drawdown
4. **Non-interest-bearing cash** — 0%, but genuinely zero-beta, and the only true dry powder
5. **AMAPX** — 2.94% yield and 0.82% fee at current levels, ~29% sub-IG/unrated; shorter duration (3.63 yrs)
6. **KWIN** — impermissible on FCNA's derivatives condition, and underperforming cash regardless

There is no fifth option hiding somewhere. It was looked for.

---

## 6. REPORT LINE

```
CANDIDATES: 17 | themes: 5 | small-mid (<$15B): 16 | passed halal: 10
```

**Notes on the count, so it is not read as more than it is.** 17 is *unique names*; the raw candidate set contained 19 entries because RMBS and FORM each appear under two themes. Of the 17: **10 PASS or PASS-PURIFY**, **3 BORDERLINE** (Techwing on debt headroom + unverified income line; Giantec on unresolved unlawful income; HUBER+SUHNER on unquantified A&D revenue), **4 FAIL** (AXTI on 9.9% unlawful income; SIVE and ESE on activity; WS on 76-87% leverage). 16 of 17 are below $15B; only LSCC ($16.17B) is not.

**This is fewer than 20 real names, and I am saying so rather than padding.** The gap is not a research failure — it is what a strict FCNA screen does to a candidate pool drawn from five AI-adjacent themes. Two of the highest-quality diversifiers in the pool (ESE, WS) were removed by the screen itself, and the pool contained no healthcare, consumer, materials or energy names at all.

**Open verification items in this report**, in priority order:
1. **RMBS** — confirm the interest-only portion of "interest and other income, net"; at 3.67% against a 5% limit with cash compounding ~$85-100m/quarter, this is the only top-5 name that can fail the screen on its own success. Re-screen quarterly.
2. **HPS.A** — pull the Q3 2026 balance sheet for the actual AEG term draw. The 19% figure is my pro forma, not a printed number.
3. **HUBER+SUHNER** — send an IR request for the aerospace & defence revenue share. It is the second-best diversifier in the report and the answer is a single disclosure away.

Secondary: AMSC's unlawful income (1.7%) and Comtrafo borrowings are both estimates; FORM's and PENG's unlawful-income figures are computed, not read off the filings; eMemory's balance sheet came from an aggregator and its interest figure is FY2024. None of those change a verdict — the headroom is wide in every case — but they should be closed before sizing, and they should be logged in `LEDGER/` as open items rather than carried as settled.