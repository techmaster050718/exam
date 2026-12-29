# IMD Scientific Assistant — Computer Science & IT

## Choose the correct cycle

| Component | SSC JE 2026 IMD route | Standalone SSC IMD 2022 |
|---|---|---|
| Screening | 50 reasoning, 50 general awareness, 100 selected technical | One combined test |
| Technical | Also 100 questions in Paper II | 100 of 200 questions |
| General | No separate English or maths section | 25 each in reasoning, maths, English and awareness |
| Time | 120 minutes each | 120 minutes total |
| Scoring | Paper I +1 and −0.25, Paper II +3 and −1 | +1 and −0.25 |

Both schemes award zero for skips. In 2026, Paper I screens and Paper II drives final merit subject to eligibility and preferences. Use the official notice for qualifications and compensatory time. Select one technical stream.

## CS syllabus map

| Area | Priorities |
|---|---|
| 2026 engineering mathematics | Discrete structures, logic, probability, linear algebra and calculus |
| 2026 digital logic and architecture | Boolean simplification, circuits, machine operations, pipelines, memory and I/O |
| 2026 programming, structures and algorithms | C, recursion, trees, graph traversal, sorting, complexity and design techniques |
| 2026 theory and compilers | Automata, grammars, decidability, parsing and code generation |
| 2026 systems | Operating systems, database design and computer networks |
| 2022 historical breadth | Computer evolution, operating systems, protection, data representation, assemblers, Unix, C, C++, Java, FORTRAN, SQL, Internet and GIS |
| Supplementary | Windows commands, software life cycle and testing. Keep cloud platforms and system design out of these simulations. |

## Computer fundamentals, architecture and digital logic

The control unit sequences an instruction. The ALU performs arithmetic and logical operations. A register holds an operand, address or status. The program counter tracks the next instruction address and the instruction register holds the decoded instruction. Interrupts divert execution to a handler. DMA transfers blocks between devices and memory without asking the CPU to copy each word.

```
Input → controller → memory ↔ cache ↔ registers ↔ ALU
                         ↕
                 persistent storage
```

SRAM uses bistable cells. DRAM refreshes charge. Flash memory persists without power. For a direct-mapped cache with 64 lines of 16 bytes each, four address bits specify the byte offset and six select the line. A 32-bit address leaves 22 tag bits. A 2 ns lookup plus a 5% chance of a 60 ns additional penalty averages 2 + 0.05 × 60 = 5 ns.

| Operation | Rule | Example |
|---|---|---|
| Two’s complement | Invert and add one | −5 in eight bits is 11111011 |
| XOR | Different input bits give 1 | 1010 XOR 0110 gives 1100 |
| De Morgan | Negating a product gives a sum of complements | NOT(A AND B) equals NOT A OR NOT B |
| D flip-flop | Capture D on the active edge | One stored bit |
| Multiplexer | n selector bits choose one of 2ⁿ inputs | Three selectors choose one of eight |

An ideal k-stage pipeline takes k + n − 1 cycles for n instructions. Add actual stalls. A signed two’s complement n-bit number ranges from −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1.

## Engineering mathematics and computation

An implication is false only for a true premise and false conclusion. For independent events multiply probabilities. For sampling without replacement update the denominator after each draw. Two red and three blue balls give a different-colour probability of 2 × 2 × 3 / (5 × 4) = 0.6. A square matrix with zero determinant is singular. For a 2 by 2 matrix use ad − bc. Locate differentiable interior extrema by setting the derivative to zero, then check endpoints.

A finite automaton recognises regular languages. Matching arbitrary nested parentheses needs a stack. A pushdown automaton recognises a context-free language. Unrestricted computation can be modelled with a Turing machine. Lexical analysis groups characters into tokens. Parsing checks grammar, semantic analysis checks types, and intermediate code supports optimisation before target code generation. A compiler may detect incompatible assignments, but it cannot guarantee that every executed array index is valid.

## Programming and data structures

```
int a[] = {4, 7, 9, 12};
int *p = a + 1;
int result = p[-1] + *(p + 2);
```

The pointer names a[1]. Its left neighbour is 4 and a displacement of two reads 12. The sum is 16. A one-past pointer may be formed but must not be dereferenced. Strings need a terminal zero byte. A structure may have padding. In C++, a virtual call through a base reference can select the derived override. Java checks array bounds at runtime. C matrices are row-major, while a standard FORTRAN array stores the first index fastest.

| Task | Standard choice | Cost or condition |
|---|---|---|
| Indexed lookup | Array | Constant time with a known index |
| Insert after a known node | Linked list | Constant time for pointer updates |
| Nested expression | Stack | Last in, first out |
| Shortest unweighted path | Queue and breadth-first search | O(V + E) with adjacency lists |
| Dictionary lookup | Hash table | Expected constant with controlled load, worst case linear |
| Ordered search | Balanced search tree | O(log n) |
| Stable comparison sort | Merge sort | O(n log n), usual array version uses O(n) extra space |
| Single-source weighted paths | Dijkstra | Nonnegative edge weights |

Binary search halves a sorted range. A recursion tree with two half-size children and linear merging costs O(n log n). A depth-first traversal can use recursion or an explicit stack. Distinguish call-stack space from the input array.

## Operating systems

A process owns an address space. Threads share process resources but have separate stacks and register contexts. A race occurs when a result depends on interleaving. A mutex protects a critical region. A counting semaphore models multiple permits.

| Pair | Distinction |
|---|---|
| FCFS and shortest job first | Arrival order versus estimated burst length |
| Round robin and priority | Time quantum versus priority order, with ageing to mitigate starvation |
| Paging and segmentation | Fixed-size pages versus variable logical units |
| FIFO and LRU | Earliest resident versus least recently accessed |
| Linux and Windows | ls and dir list files in the respective command interpreters, ip addr and ipconfig display interfaces |

A deadlock requires mutual exclusion, hold and wait, no preemption and circular wait. Break circular wait by ordering resource acquisition. A page fault loads a missing page. A TLB miss can occur even if the page is resident. In a 4 KiB page system address 12,300 is page 3, offset 12. Unix hard links share an inode. An access matrix associates domains with permitted object operations. An overlay reuses memory for mutually exclusive program components.

## Networks and security

| Layer | Work and examples |
|---|---|
| Application | DNS resolves names, DHCP leases configuration, HTTP serves resources, FTP transfers files |
| Transport | TCP provides an ordered byte stream. UDP supplies datagrams |
| Network | IP forwarding and longest-prefix routing by routers |
| Link | Switches learn MAC addresses. Frame checks detect transmission errors |
| Physical | Signals, repeaters and hubs |

The OSI model separates session and presentation above transport. The Internet model groups these services with applications. IPv4 uses 32 bits and IPv6 uses 128. A /27 IPv4 subnet spans 32 addresses. For 192.0.2.77/27 the network is .64, broadcast .95 and ordinary host range .65 to .94. A hub shares a collision domain. A gateway connects networks or translates protocols. A full undirected mesh requires n(n−1)/2 links.

HTTPS uses TLS. Authentication verifies identity and authorisation checks permissions. Encryption protects confidentiality, authenticated integrity detects unauthorised changes, and a digital signature permits verification against a public key. Apply least privilege and parameterised SQL.

## DBMS and SQL

A candidate key is a minimal unique identifier. A primary key is the selected candidate key. A foreign key enforces a reference. The external, conceptual and internal schemas separate user views, logical design and physical storage.

| Normal form | Check |
|---|---|
| 1NF | Values belong to atomic attribute domains |
| 2NF | No partial dependency of a non-prime attribute on a candidate key |
| 3NF | Each nontrivial dependency has a superkey determinant or a prime dependent attribute |
| BCNF | Every determinant of a nontrivial dependency is a superkey |

For x values 4, NULL, 8, COUNT(*) gives 3, COUNT(x) gives 2 and AVG(x) gives 6. WHERE filters rows before grouping. HAVING filters groups. Joining a key occurring twice on the left with three matches on the right produces six pairs. A left join preserves unmatched left rows with nulls.

Atomicity groups changes into one outcome, consistency preserves constraints, isolation limits interference, and durability preserves commits. Conflicting lock orders can create deadlocks. B+ tree leaves support ordered range scans. Hash indexes specialise in equality lookups.

## Historical technologies and software engineering

An assembler maps symbolic instructions to machine code. Pass one can assign addresses to symbols and pass two can resolve forward references. HTML describes document structure, XML represents tagged data, and URLs identify resources. A GIS raster stores cells while vectors record points, lines and polygons. At 1 to 50,000, a 2 cm map length represents 1 km on the ground.

Requirements precede design, implementation, testing and maintenance in a simple waterfall model. Iterative delivery revisits requirements. Spiral development explicitly reviews risk. Unit tests isolate one component, integration tests exercise boundaries, regression tests guard existing behaviour and acceptance tests check user requirements.

## Aptitude formulas and solved examples

| Problem | Method |
|---|---|
| Successive percentage changes | Multiply growth factors. A 20% rise and 20% fall leave 96% |
| Profit | Divide selling price minus cost by cost before converting to percent |
| Interest | Simple interest is Prt/100. Annual compound amount is P(1 + r/100)ᵗ |
| Pipes and work | Add reciprocal times for filling, subtract for draining |
| Equal distances | Mean speed is 2uv/(u + v) |
| Mixtures | Divide total solute by total volume |
| Geometry | Circle area πr², cylinder volume πr²h, sin²θ + cos²θ = 1 |

A pipe fills in 6 hours and a leak drains in 10 hours. The net rate is 1/6 − 1/10 = 1/15 tank per hour, giving 15 hours. For data interpretation, distinguish a percentage-point change from a relative percentage change.

## Reasoning and English

Map east and north to positive coordinates. In ranking problems draw both end positions before counting the interval. For a clock compare 30h + 0.5m with 6m and choose the smaller angle. A vertical mirror reverses each row. A water image reverses row order. A statement about all members of a set does not by itself guarantee the set is nonempty.

Locate the finite verb and its true subject. “Each of the gauges is calibrated” takes a singular verb. Choose a or an by sound. Use “since” with a starting point and “for” with duration. Passive voice preserves tense and uses a past participle. For a cloze passage read both sides of the blank and confirm the passage’s tense. Answer comprehension from the passage before applying background knowledge.

## General science

Force changes momentum, work is the force component along displacement times distance, and power is work per unit time. In a circuit V = IR for an ohmic resistor. For waves v = fλ. Equal changes in Celsius and kelvin have the same magnitude. Isotopes share proton count. In biology distinguish energy release in respiration from light-driven carbon fixation. For current events record the date, issuing agency and primary announcement.

## Weather · IMD organisation and services

IMD began in 1875. Its headquarters in New Delhi and regional centres in New Delhi, Mumbai, Chennai, Kolkata, Nagpur and Guwahati support a national observation and forecasting network under the Ministry of Earth Sciences. Offices collect surface and upper-air data, predict weather and monitor climate.

Cyclone services issue track and impact information. Aviation weather supports visibility, cloud and wind decisions. Agricultural advisories connect forecast rainfall to sowing, irrigation and harvesting. Climate monitoring compares observations with long-term normals.

[IMD history](https://mausam.imd.gov.in/imd_latest/contents/history.php) · [IMD mandate](https://mausam.imd.gov.in/imd_latest/contents/mandate.php)

## Weather · Atmospheric science

Dry air contains about 78% nitrogen, 21% oxygen and nearly 1% argon by volume. Water vapour varies. Pressure is force per area and decreases with height. Most weather occurs in the troposphere. Stratospheric ozone absorbs ultraviolet light. The mesosphere cools toward the mesopause. Temperatures increase again in the thermosphere.

Relative humidity is actual vapour pressure divided by saturation vapour pressure at the same temperature, multiplied by 100. At 12 hPa actual and 20 hPa saturation it is 60%. Dew point is the temperature at which cooling at constant pressure and unchanged moisture reaches saturation.

The lapse rate measures temperature decrease per unit height. Unsaturated parcels cool by roughly 9.8 K/km as they rise. Condensation releases latent heat and reduces cooling. An environmental lapse rate between the moist and dry adiabatic rates indicates conditional instability. A temperature inversion inhibits mixing.

Solar shortwave radiation heats the surface. Albedo measures the reflected fraction. Conduction transfers heat by contact, convection by vertical motion and advection by horizontal flow. Earth emits thermal infrared radiation.

## Weather · Monsoon, circulation and extremes

The seasonal pressure contrast and shifting tropical convergence draw moisture from the Arabian Sea and Bay of Bengal during the southwest monsoon. Uplift on the Western Ghats favours windward rain and a lee rain shadow. The retreating monsoon brings important October to December rainfall to southeast India. Western disturbances bring winter rain and snow to the northwest and Himalayas.

Pressure differences accelerate air. Coriolis deflection is rightward in the Northern Hemisphere and leftward in the Southern Hemisphere. Narrow upper-level jet streams steer weather systems. Northern Hemisphere anticyclones generally have clockwise surface outflow. Tropical cyclones draw energy from warm oceans and condensation. Their strongest winds often surround a calmer eye.

Thunderstorms need moisture, instability and lift. Heatwaves and cold waves depend on local criteria and departures from normal. Fog forms when near-surface air saturates, often through night cooling or warm air crossing a colder surface. Cirrus is high and fibrous, altocumulus mid-level and patchy, stratus low and layered. Nimbostratus favours widespread steady rain and cumulonimbus convective showers.

## Weather · Climate variability

ENSO couples tropical Pacific ocean and atmospheric changes. El Niño warms the central and eastern equatorial Pacific relative to normal. La Niña cools it. The Indian Ocean Dipole compares western and southeastern tropical Indian Ocean temperature anomalies. These influences change monsoon probabilities without fixing the outcome of a season. Climate change concerns persistent shifts in climate statistics over decades or longer.

[WMO on ENSO](https://wmo.int/media/press-release/wmo-prepare-el-nino)

## Weather · Instrument reference

Compare the measured variable, the physical sensing mechanism and the operational use. A psychrometer uses two thermometers. A radiosonde samples a vertical profile during ascent.

| Instrument | Measurement | Working principle | Application |
|---|---|---|---|
| Barometer | Air pressure | Aneroid capsule deformation or liquid column balance | Track pressure falls |
| Thermometer | Temperature | Thermal expansion or resistance change | Screened air observation |
| Hygrometer | Humidity | Moisture changes capacitance | Monitor saturation |
| Psychrometer | Humidity | Wet-bulb evaporative cooling relative to dry bulb | Estimate vapour pressure |
| Anemometer | Wind speed | Cup rotation or ultrasonic transit time | Surface wind and gusts |
| Wind vane | Wind direction | Aerodynamic alignment relative to north | Identify where wind comes from |
| Rain gauge | Precipitation depth | Catch volume per area or calibrated tipping | Accumulated rainfall |
| Radiosonde | Temperature, pressure and humidity aloft | Balloon sensors transmit readings | Upper-air profiles |
| Ceilometer | Cloud-base height | Timed laser backscatter | Airfield cloud monitoring |
| Pyranometer | Solar irradiance | Shortwave detector over a hemisphere | Surface radiation budget |
| Weather radar | Reflectivity and radial velocity | Microwave backscatter and Doppler shift | Storm tracking |
| Automatic weather station | Multiple local variables | Sensor sampling, data logging and telemetry | Continuous remote observation |

## Weather · Observation to forecast

Surface stations and balloons measure local conditions. Doppler radar detects motion along the beam, so a cross-beam wind can produce zero radial velocity. A 200 microsecond radar round trip at 300,000 km/s puts the target 30 km away.

INSAT-3DS carries an imager and sounder. Visible channels use reflected sunlight. Thermal infrared observations support night-time cloud analysis. Remote sensing provides spatial context and GIS overlays rainfall, drainage and settlements.

Quality checks flag missing, implausible or inconsistent observations. Assimilation combines observations with an earlier forecast. Supercomputers divide the model grid among processors to integrate numerical weather prediction equations. Ensembles sample uncertainty. AI can correct systematic forecast errors when evaluated against independent observations.

IMD warning colours progress from green for no warning through yellow for awareness and orange for preparedness to red for action. Consult live official bulletins for local instructions.

[ISRO INSAT-3DS](https://www.isro.gov.in/ISRO_EN/GSLV-F14_INSAT-3DS_mission.html) · [MoES on forecasting](https://www.moes.gov.in/sites/default/files/1961English.pdf) · [IMD forecasting procedure](https://mausam.imd.gov.in/imd_latest/contents/pdf/forecasting_sop.pdf) · [WMO observation methods](https://public.wmo.int/activities/instruments-and-methods-of-observation-programme-imop/instruments-and-methods-of-observation-programme)

## Final recall

Write each paper’s marking rule from memory. Trace one pointer example, one SQL query with NULL, one scheduling sequence and one subnet. Check which mistakes came from reading, units or missing concepts. Review supplementary weather facts separately.

[SSC JE 2026 notice](https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/JE_HINDI_15092026.pdf) · [SSC Scientific Assistant 2022](https://ssc.nic.in/SSCFileServer/PortalManagement/UploadedFiles/notice_IMD_30092022.pdf)
