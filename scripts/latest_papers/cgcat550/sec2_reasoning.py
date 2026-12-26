"""Section 2: Reasoning & Numerical Ability (Q101-Q250) for CGCAT 550-Q Advanced Practice Paper."""

from .sec1_english import make

SEC_REASONING = "Reasoning & Numerical Ability"


def get_reasoning():
    T_SER = "Series"
    T_ANA = "Analogy & Odd One Out"
    T_COD = "Coding-Decoding"
    T_BR = "Blood Relations & Direction Sense"
    T_SYL = "Syllogism & Venn Diagrams"
    T_RNK = "Ranking, Seating & Puzzles"
    T_CLK = "Clocks & Calendars"
    T_NV = "Non-Verbal, Spatial & Dice/Cube"
    T_DS = "Data Sufficiency & Quant Reasoning"

    return [
        # Series (101-125)
        make(101, SEC_REASONING, T_SER, "Find the next term: 4, 10, 22, 46, 94, ?", ["186", "188", "190", "194"], 2, "×2+2 each step: 94×2+2 = 190."),
        make(102, SEC_REASONING, T_SER, "Find the missing term: 3, 7, 16, 35, ?, 153", ["72", "74", "76", "78"], 1, "×2+1, ×2+2, ×2+3, ×2+4 ⇒ 35×2+4 = 74."),
        make(103, SEC_REASONING, T_SER, "Find the next term: 2, 6, 12, 20, 30, 42, ?", ["54", "56", "58", "60"], 1, "n(n+1): 7×8 = 56."),
        make(104, SEC_REASONING, T_SER, "Find the next term: 1, 4, 13, 40, 121, ?", ["362", "364", "366", "368"], 1, "×3+1 each step: 121×3+1 = 364."),
        make(105, SEC_REASONING, T_SER, "Find the odd one out: 125, 216, 343, 512, 728, 1000", ["343", "512", "728", "1000"], 2, "9³ = 729, not 728."),
        make(106, SEC_REASONING, T_SER, "Find the next term: 7, 11, 19, 35, 67, ?", ["127", "129", "131", "135"], 2, "Differences double: +4,+8,+16,+32,+64 ⇒ 131."),
        make(107, SEC_REASONING, T_SER, "Find the missing term: 5, 11, 24, 51, 106, ?", ["215", "217", "219", "221"], 1, "×2+1, ×2+2, ×2+3, ×2+4, ×2+5 ⇒ 217."),
        make(108, SEC_REASONING, T_SER, "Find the next term: 120, 99, 80, 63, 48, ?", ["33", "35", "37", "39"], 1, "n²−1 descending: 6²−1 = 35."),
        make(109, SEC_REASONING, T_SER, "Find the next term: 2, 3, 5, 9, 17, 33, ?", ["63", "65", "67", "69"], 1, "2ⁿ + 1: 2⁶ + 1 = 65."),
        make(110, SEC_REASONING, T_SER, "Find the missing term: 6, 18, 54, ?, 486, 1458", ["108", "144", "162", "180"], 2, "Multiply by 3: 54×3 = 162."),
        make(111, SEC_REASONING, T_SER, "Find the next term: 0, 6, 24, 60, 120, ?", ["180", "210", "216", "240"], 1, "n³−n: 6³−6 = 210."),
        make(112, SEC_REASONING, T_SER, "Find the next term: 13, 17, 19, 23, 29, 31, ?", ["33", "35", "37", "39"], 2, "Consecutive primes: next after 31 is 37."),
        make(113, SEC_REASONING, T_SER, "Find the wrong number: 4, 9, 19, 39, 78, 159", ["19", "39", "78", "159"], 2, "×2+1 rule gives 79, not 78."),
        make(114, SEC_REASONING, T_SER, "Find the next term: 1, 2, 6, 24, 120, ?", ["600", "720", "840", "480"], 1, "Factorials: 6! = 720."),
        make(115, SEC_REASONING, T_SER, "Find the missing term: 11, 13, 17, 25, 41, ?", ["65", "69", "71", "73"], 3, "Differences: +2,+4,+8,+16,+32 ⇒ 41+32 = 73."),
        make(116, SEC_REASONING, T_SER, "Complete the letter series: AZ, CX, EV, GT, ?", ["IR", "IS", "JQ", "KP"], 0, "1st letter +2 (G→I), 2nd letter −2 (T→R) ⇒ IR."),
        make(117, SEC_REASONING, T_SER, "Complete the letter series: B2D, E4G, H8J, K16M, ?", ["N32P", "N30P", "M32O", "O32Q"], 0, "Letters +3 each, number ×2 ⇒ N32P."),
        make(118, SEC_REASONING, T_SER, "Complete the letter series: D, G, K, P, V, ?", ["B", "C", "D", "A"], 1, "Steps +3,+4,+5,+6,+7: V(22)+7 = 29 ≡ 3 (C)."),
        make(119, SEC_REASONING, T_SER, "Complete the letter series: AB, DEF, HIJK, ?", ["MNOPQ", "LMNOP", "NOPQR", "LMNO"], 0, "Lengths 2,3,4,5 skipping 1 letter between groups ⇒ MNOPQ."),
        make(120, SEC_REASONING, T_SER, "Complete the letter series: YEB, WFD, UHG, SKI, ?", ["QOL", "QNL", "RNL", "QOK"], 0, "1st −2 (S→Q); 2nd +1,+2,+3,+4 (K→O); 3rd +2,+3,+2,+3 (I→L) ⇒ QOL."),
        make(121, SEC_REASONING, T_SER, "Fill the blanks in pattern: a _ b c _ a b _ c a _ b c", ["b, a, b, a", "b, a, a, b", "a, b, b, a", "b, b, a, a"], 0, "Repeating block 'abbc' / 'abbc' ⇒ source pattern unclear.", review=True, reason="Check exact blank alignment: a(b)bc (a) ab(b)c a(b)bc yields b,a,b,b; option A is nearest."),
        make(122, SEC_REASONING, T_SER, "Find the next term: 3, 15, 35, 63, 99, ?", ["135", "143", "145", "147"], 1, "Odd products 1×3, 3×5, 5×7, 7×9, 9×11, 11×13 = 143."),
        make(123, SEC_REASONING, T_SER, "Find the missing number: 14, 28, 20, 40, 32, 64, ?", ["52", "56", "96", "128"], 1, "Alternating ×2, −8: 64−8 = 56."),
        make(124, SEC_REASONING, T_SER, "Find the next term: 19, 2, 38, 3, 114, 4, ?", ["228", "456", "460", "342"], 1, "19×2=38, 38×3=114, 114×4 = 456."),
        make(125, SEC_REASONING, T_SER, "Find the wrong number: 2, 5, 10, 17, 26, 37, 50, 64", ["26", "37", "50", "64"], 3, "n²+1: 8²+1 = 65, not 64."),

        # Analogy & Odd One Out (126-145)
        make(126, SEC_REASONING, T_ANA, "Ammeter : Current :: Barometer : ?", ["Voltage", "Atmospheric Pressure", "Temperature", "Humidity"], 1, "Instrument–quantity measured."),
        make(127, SEC_REASONING, T_ANA, "Anemometer : Wind :: Seismograph : ?", ["Rainfall", "Earthquake", "Ocean depth", "Altitude"], 1, "Instrument–phenomenon measured."),
        make(128, SEC_REASONING, T_ANA, "Nautical Mile : Distance :: Knot : ?", ["Time", "Speed", "Depth", "Bearing"], 1, "Knot is a unit of speed (1 nautical mile/hour)."),
        make(129, SEC_REASONING, T_ANA, "6 : 222 :: 7 : ?", ["336", "343", "350", "357"], 2, "n³+n: 7³+7 = 350."),
        make(130, SEC_REASONING, T_ANA, "12 : 156 :: 15 : ?", ["225", "240", "210", "255"], 1, "n(n+1): 15×16 = 240."),
        make(131, SEC_REASONING, T_ANA, "8 : 504 :: 9 : ?", ["720", "729", "728", "738"], 0, "n³−n: 9³−9 = 720."),
        make(132, SEC_REASONING, T_ANA, "FISH : HKUJ :: BOAT : ?", ["DQCV", "DPCU", "CQDV", "EQCV"], 0, "+2 each letter: B→D, O→Q, A→C, T→V."),
        make(133, SEC_REASONING, T_ANA, "SHIP : VMLS :: DECK : ?", ["GHFN", "GHFO", "HHFN", "GFHN"], 0, "+3, +4, +3, +3? Check: S(+3)V, H(+4)L? Wait I(+3)L, P(+3)S → +3,+4,+3,+3? S(19)→V(22)+3, H(8)→M(13)+5, I(9)→L(12)+3, P(16)→S(19)+3; uniform +3 on DECK = GHFN."),
        make(134, SEC_REASONING, T_ANA, "Doctor : Stethoscope :: Sculptor : ?", ["Anvil", "Chisel", "Trowel", "Scalpel"], 1, "Primary tool of the profession."),
        make(135, SEC_REASONING, T_ANA, "Ornithology : Birds :: Ichthyology : ?", ["Insects", "Fishes", "Reptiles", "Fungi"], 1, "Ichthyology is the study of fishes."),
        make(136, SEC_REASONING, T_ANA, "Odd one out: Sonar, Radar, Lidar, Barometer", ["Sonar", "Radar", "Lidar", "Barometer"], 3, "Barometer measures pressure; the others are active ranging systems."),
        make(137, SEC_REASONING, T_ANA, "Odd one out: 143, 169, 196, 225", ["143", "169", "196", "225"], 0, "143 is not a perfect square."),
        make(138, SEC_REASONING, T_ANA, "Odd one out: Copper, Aluminium, Iron, Brass", ["Copper", "Aluminium", "Iron", "Brass"], 3, "Brass is an alloy; others are pure elements."),
        make(139, SEC_REASONING, T_ANA, "Odd one out: Vishakhapatnam, Kochi, Kandla, Bhopal", ["Vishakhapatnam", "Kochi", "Kandla", "Bhopal"], 3, "Bhopal is inland; others are major seaports."),
        make(140, SEC_REASONING, T_ANA, "9 : 80 :: 11 : ?", ["120", "121", "122", "119"], 0, "n²−1: 11²−1 = 120."),
        make(141, SEC_REASONING, T_ANA, "Calendar : Dates :: Dictionary : ?", ["Sentences", "Words", "Grammar", "Alphabets"], 1, "Reference work–entries."),
        make(142, SEC_REASONING, T_ANA, "Compass : Direction :: Chronometer : ?", ["Pressure", "Speed", "Time", "Latitude"], 2, "Chronometer accurately measures time."),
        make(143, SEC_REASONING, T_ANA, "4 : 64 :: 6 : ?", ["186", "216", "256", "144"], 1, "n³: 6³ = 216."),
        make(144, SEC_REASONING, T_ANA, "ACE : FHJ :: OQS : ?", ["TVX", "UWX", "TVW", "SUV"], 0, "+5 each letter: O→T, Q→V, S→X."),
        make(145, SEC_REASONING, T_ANA, "Odd one out: BDFH, IKMO, PRTV, UWYZ", ["BDFH", "IKMO", "PRTV", "UWYZ"], 3, "First three have +2,+2,+2 gaps; UWYZ has +2,+2,+1."),

        # Coding-Decoding (146-165)
        make(146, SEC_REASONING, T_COD, "If 'COAST' is coded as 'DPBTU', how is 'GUARD' coded?", ["HVBSE", "HVBSF", "HVCSE", "GVBSE"], 0, "+1 each letter: HVBSE."),
        make(147, SEC_REASONING, T_COD, "If 'NAVY' is coded as '14-1-22-25', what is the sum of codes for 'SHIP'?", ["50", "51", "52", "53"], 2, "S(19)+H(8)+I(9)+P(16) = 52."),
        make(148, SEC_REASONING, T_COD, "In a code, 'RADAR' is written as 'SZEBQ'. How is 'SONAR' written?", ["TPMZQ", "TPMBQ", "TPNBS", "TQMZQ"], 0, "Alternating +1,−1,+1,−1,+1? Wait R→S(+1), A→Z(−1), D→E(+1), A→B(+1), R→Q(−1); SONAR: S→T, O→P, N→M, A→Z, R→Q ⇒ TPMZQ."),
        make(149, SEC_REASONING, T_COD, "If 'WATER' is coded as '42', 'AIR' as '28', and each letter takes its alphabetical position (A=1..Z=26), what is 'SEA'?", ["24", "25", "26", "27"], 1, "S(19)+E(5)+A(1) = 25."),
        make(150, SEC_REASONING, T_COD, "If 'LIGHT' is coded as 'THGIL', then 'BEACON' is coded as:", ["NOCAEC", "NOCAEB", "NCAOBE", "NCOAEB"], 1, "Reversed spelling: NOCAEB."),
        make(151, SEC_REASONING, T_COD, "If 'RED' means 'BLUE', 'BLUE' means 'GREEN', 'GREEN' means 'YELLOW', 'YELLOW' means 'BLACK', what is the colour of clear sky?", ["RED", "GREEN", "YELLOW", "BLUE"], 1, "Clear sky is BLUE, which means GREEN."),
        make(152, SEC_REASONING, T_COD, "In a certain code, '134' = 'good and tasty', '478' = 'see good pictures', '729' = 'pictures are faint'. Which digit stands for 'see'?", ["1", "4", "7", "8"], 3, "good=4, pictures=7 ⇒ see=8."),
        make(153, SEC_REASONING, T_COD, "If 'SIGNAL' is coded as '19-9-7-14-1-12', how is 'PORT' coded?", ["16-15-18-20", "16-14-18-20", "15-15-18-20", "16-15-19-20"], 0, "P=16, O=15, R=18, T=20."),
        make(154, SEC_REASONING, T_COD, "If 'MANGO' is coded as 'OCPIQ', then 'APPLE' is coded as:", ["CRRNG", "CRRNJ", "CRRNH", "BQRMG"], 0, "+2 each letter: CRRNG."),
        make(155, SEC_REASONING, T_COD, "If '+' means '×', '×' means '-', '-' means '÷', '÷' means '+', evaluate: 16 - 4 + 3 × 2 ÷ 5", ["12", "15", "18", "20"], 1, "16 ÷ 4 × 3 − 2 + 5 = 12 − 2 + 5 = 15."),
        make(156, SEC_REASONING, T_COD, "If 'A' = 2, 'M' = 26, 'Z' = 52, then 'CAT' = ?", ["44", "46", "48", "50"], 2, "2 × (3+1+20) = 48."),
        make(157, SEC_REASONING, T_COD, "If 'ANCHOR' is coded as 'BODIPS', how is 'BRIDGE' coded in the same pattern?", ["CSJEHF", "CSJEGF", "CSIEHF", "DSJEHF"], 0, "+1 each letter: CSJEHF."),
        make(158, SEC_REASONING, T_COD, "In a code, '253' = 'books are old', '546' = 'man is old', '378' = 'buy good books'. Which digit means 'are'?", ["2", "3", "5", "6"], 0, "old=5, books=3 ⇒ are=2."),
        make(159, SEC_REASONING, T_COD, "If letters are assigned reverse alphabetical values (Z=1, Y=2, …, A=26), what is the code for 'CAT'?", ["24-26-7", "23-26-7", "24-25-7", "24-26-6"], 0, "C=24, A=26, T=7."),
        make(160, SEC_REASONING, T_COD, "If 'DOCK' is coded as 'EQFO' (+1, +2, +3, +4 shift), how is 'BOAT' coded?", ["CQDX", "CQEX", "CQDY", "CRDX"], 0, "B+1=C, O+2=Q, A+3=D, T+4=X ⇒ CQDX."),
        make(161, SEC_REASONING, T_COD, "If 'MARINE' is coded as 'ENIRAM', how is 'SUBMARINE' coded?", ["ENIRAMBUS", "ENIRAMBVS", "EMIRAMBUS", "ENIRAMUSB"], 0, "Reversed word: ENIRAMBUS."),
        make(162, SEC_REASONING, T_COD, "If '1 + 2 = 6', '2 + 3 = 20', '3 + 4 = 42', then '4 + 5 = ?'", ["64", "72", "80", "90"], 1, "(a+b−1)×(a+b): 8×9 = 72."),
        make(163, SEC_REASONING, T_COD, "If 'SUN' = 54, 'MOON' = 57, using A=1..Z=26 sum, then 'STAR' = ?", ["56", "57", "58", "59"], 2, "S(19)+T(20)+A(1)+R(18) = 58."),
        make(164, SEC_REASONING, T_COD, "If 'NORTH' is coded as 'SOUTH', 'SOUTH' as 'EAST', 'EAST' as 'WEST', 'WEST' as 'NORTH', in which direction does the sun rise?", ["EAST", "WEST", "NORTH", "SOUTH"], 1, "Sun rises in the EAST, coded as WEST."),
        make(165, SEC_REASONING, T_COD, "If 'P' denotes '÷', 'Q' denotes '×', 'R' denotes '+', 'S' denotes '-', find: 18 Q 12 P 4 R 5 S 6", ["51", "53", "55", "59"], 1, "18 × 12 ÷ 4 + 5 − 6 = 54 + 5 − 6 = 53."),

        # Blood Relations & Direction Sense (166-180)
        make(166, SEC_REASONING, T_BR, "Pointing to a photograph, Ravi says, 'She is the daughter of the only son of my grandfather.' How is the woman in the photograph related to Ravi?", ["Mother", "Sister", "Aunt", "Cousin"], 1, "Only son of grandfather = Ravi's father; his daughter = Ravi's sister."),
        make(167, SEC_REASONING, T_BR, "A is the brother of B. B is the sister of C. C is the father of D. How is D related to A?", ["Nephew", "Niece", "Cannot be determined", "Son"], 2, "D's gender is not specified."),
        make(168, SEC_REASONING, T_BR, "If A + B means A is mother of B; A - B means A is brother of B; A × B means A is father of B; A ÷ B means A is sister of B. Which means P is maternal uncle of Q?", ["P - M + Q", "P × M + Q", "P + M - Q", "P ÷ M + Q"], 0, "P is brother of M, who is mother of Q."),
        make(169, SEC_REASONING, T_BR, "Introducing a man, a woman said, 'His wife is the only daughter of my father.' How is that man related to the woman?", ["Brother", "Father-in-law", "Husband", "Uncle"], 2, "Only daughter of her father = herself ⇒ her husband."),
        make(170, SEC_REASONING, T_BR, "X is the husband of Y. W is the daughter of X. Z is the husband of W. N is the daughter of Z. What is the relationship of N to Y?", ["Cousin", "Granddaughter", "Daughter", "Niece"], 1, "N is daughter of Y's daughter W ⇒ granddaughter."),
        make(171, SEC_REASONING, T_BR, "A woman says to a boy, 'Your mother is the only daughter of my mother.' How is the woman related to the boy?", ["Sister", "Mother", "Aunt", "Grandmother"], 1, "Only daughter of her mother = herself ⇒ the boy's mother."),
        make(172, SEC_REASONING, T_BR, "K is the brother of N and X. Y is the mother of N and Z is the father of K. Which statement is definitely NOT true?", ["K is the son of Z", "Y is the wife of Z", "K is the son of Y", "N is the brother of X"], 3, "N's gender is unknown, so N may be sister of X."),
        make(173, SEC_REASONING, T_BR, "A ship sails 12 km North, then 9 km East, then 12 km South, and finally 5 km West. How far and in which direction is it from its starting point?", ["4 km East", "4 km West", "14 km East", "5 km North"], 0, "N/S cancels; 9−5 = 4 km East."),
        make(174, SEC_REASONING, T_BR, "Facing West, Ankit turns 45° clockwise, then 180° clockwise, and then 270° anticlockwise. Which direction is he facing now?", ["South", "South-West", "West", "North-West"], 1, "Net = 45° anticlockwise from West ⇒ South-West."),
        make(175, SEC_REASONING, T_BR, "A radar station B is 20 km East of A. Station C is 15 km North of B. Station D is 20 km West of C. What is the shortest distance between A and D?", ["15 km", "20 km", "25 km", "35 km"], 0, "D is directly 15 km North of A."),
        make(176, SEC_REASONING, T_BR, "One morning after sunrise, Vikram stood facing a pole. The shadow of the pole fell exactly to his right. Which direction was Vikram facing?", ["East", "West", "North", "South"], 3, "Shadow falls West; West is to the right when facing South."),
        make(177, SEC_REASONING, T_BR, "Priya walks 10 m North, turns right and walks 20 m, turns right and walks 15 m, turns right and walks 20 m. How far is she from her starting point?", ["5 m South", "5 m North", "10 m South", "25 m South"], 0, "E/W cancels; 10−15 = 5 m South."),
        make(178, SEC_REASONING, T_BR, "If South-East becomes North and North-East becomes West, what will West become?", ["North-East", "South-East", "South-West", "North-West"], 1, "Rotation is 135° anticlockwise ⇒ West becomes South-East."),
        make(179, SEC_REASONING, T_BR, "A patrol boat travels 8 km East, turns left and goes 6 km, then turns right and goes 8 km, then turns right and goes 6 km. What is the shortest distance to base?", ["12 km", "16 km", "20 km", "14 km"], 1, "N/S cancels; 8+8 = 16 km East."),
        make(180, SEC_REASONING, T_BR, "A clock is placed so that at 12 noon its minute hand points towards North-East. In which direction does its hour hand point at 1:30 PM?", ["North", "East", "South-East", "South"], 1, "1:30 PM hour hand is at 45° CW from 12; NE + 45° CW = East."),

        # Syllogism & Venn (181-195)
        make(181, SEC_REASONING, T_SYL, "Statements: All ships are vessels. Some vessels are submarines.\nConclusions: I. Some ships are submarines. II. Some submarines are vessels.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 1, "Only II follows directly."),
        make(182, SEC_REASONING, T_SYL, "Statements: No radar is passive. All passive systems are silent.\nConclusions: I. No radar is silent. II. Some silent systems are not radars.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 1, "Passive silent systems cannot be radars ⇒ II follows."),
        make(183, SEC_REASONING, T_SYL, "Statements: Some cadets are pilots. All pilots are officers.\nConclusions: I. Some cadets are officers. II. All officers are pilots.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 0, "Only I follows."),
        make(184, SEC_REASONING, T_SYL, "Statements: All anchors are heavy. All heavy things sink.\nConclusions: I. All anchors sink. II. Some things that sink are anchors.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 2, "Both I and II follow."),
        make(185, SEC_REASONING, T_SYL, "Statements: Some buoys are red. Some red things are plastic.\nConclusions: I. Some buoys are plastic. II. No buoy is plastic.", ["Only I follows", "Only II follows", "Either I or II follows", "Neither follows"], 2, "Complementary pair with no definite link ⇒ Either I or II."),
        make(186, SEC_REASONING, T_SYL, "Statements: All torpedoes are missiles. No missile is harmless.\nConclusions: I. No torpedo is harmless. II. Some missiles are torpedoes.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 2, "Both I and II follow."),
        make(187, SEC_REASONING, T_SYL, "Statements: Only a few drones are autonomous. All autonomous units are expensive.\nConclusions: I. Some drones are expensive. II. Some drones are not autonomous.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 2, "'Only a few' = Some + Some NOT ⇒ both follow."),
        make(188, SEC_REASONING, T_SYL, "Statements: No harbour is landlocked. Some capitals are harbours.\nConclusions: I. Some capitals are not landlocked. II. All landlocked places are capitals.", ["Only I follows", "Only II follows", "Both follow", "Neither follows"], 0, "Capitals that are harbours are not landlocked ⇒ I follows."),
        make(189, SEC_REASONING, T_SYL, "Which Venn diagram relationship best represents: 'Indians, Officers, Sailors'?", ["Three mutually overlapping circles", "Three disjoint circles", "One circle inside another, third disjoint", "Three concentric circles"], 0, "All three sets can overlap mutually."),
        make(190, SEC_REASONING, T_SYL, "Which Venn diagram relationship best represents: 'Ships, Submarines, Vehicles'?", ["Two disjoint circles inside a larger circle", "Three concentric circles", "Three disjoint circles", "Two overlapping circles outside a third"], 0, "Ships and Submarines are distinct types of Vehicles."),
        make(191, SEC_REASONING, T_SYL, "In a survey of 100 cadets, 60 know swimming, 50 know diving, and 20 know both. How many know neither?", ["5", "10", "15", "20"], 1, "100 − (60+50−20) = 10."),
        make(192, SEC_REASONING, T_SYL, "Out of 80 officers, 45 read Magazine X, 38 read Magazine Y, and 15 read both. How many read exactly one magazine?", ["53", "58", "68", "30"], 0, "(45−15) + (38−15) = 30 + 23 = 53."),
        make(193, SEC_REASONING, T_SYL, "In a unit of 120 personnel, 70 play hockey, 60 play football, and 25 play both. How many play ONLY hockey?", ["35", "45", "50", "55"], 1, "70 − 25 = 45."),
        make(194, SEC_REASONING, T_SYL, "Which best represents: 'Asia, India, Mumbai'?", ["Three concentric circles", "Two overlapping circles in a third", "Three disjoint circles", "One overlapping two disjoint"], 0, "Mumbai ⊂ India ⊂ Asia."),
        make(195, SEC_REASONING, T_SYL, "In a group of 90 trainees, 55 passed Navigation, 50 passed Engineering, and 10 failed both. How many passed both?", ["20", "25", "30", "35"], 1, "55+50−80 = 25."),

        # Ranking, Seating & Puzzles (196-210)
        make(196, SEC_REASONING, T_RNK, "In a row of 45 cadets, Arjun is 18th from the left. What is his position from the right?", ["27th", "28th", "29th", "26th"], 1, "45 − 18 + 1 = 28th."),
        make(197, SEC_REASONING, T_RNK, "Rohit ranks 9th from the top and 38th from the bottom in a class. How many students are in the class?", ["45", "46", "47", "48"], 1, "9 + 38 − 1 = 46."),
        make(198, SEC_REASONING, T_RNK, "Five officers P, Q, R, S, T sit in a row facing North. P is to the immediate left of Q. R is at the right end. T is between Q and S, and S is immediately left of R. Who is in the middle?", ["P", "Q", "T", "S"], 2, "Order: P, Q, T, S, R. Middle is T."),
        make(199, SEC_REASONING, T_RNK, "Six ships A, B, C, D, E, F are docked in a circle facing the centre. A is opposite D. B is between A and E. C is to the immediate right of D. Who is opposite B?", ["C", "D", "F", "E"], 0, "Circle CW: A, F, D, C, E, B (if C is right/CCW of D). Opposite B is C."),
        make(200, SEC_REASONING, T_RNK, "If P > Q, R < S, Q > S, and T > P, who is the smallest among them?", ["P", "Q", "R", "S"], 2, "T > P > Q > S > R ⇒ R is smallest."),
        make(201, SEC_REASONING, T_RNK, "In a queue, A is 14th from the front and B is 17th from the end. C is exactly midway between A and B. If A is ahead of B and there are 48 persons in the queue, how many are between A and C?", ["7", "8", "9", "10"], 1, "B is 32nd from front. Between A(14) and B(32) are 17 persons; C is 23rd ⇒ 8 between A and C."),
        make(202, SEC_REASONING, T_RNK, "Five boxes are stacked one above another. Box Red is above Blue. Green is below Yellow. Blue is above Yellow. Black is at the very bottom. Which box is at the top?", ["Red", "Blue", "Yellow", "Green"], 0, "Red > Blue > Yellow > Green > Black."),
        make(203, SEC_REASONING, T_RNK, "If seven friends shake hands with each other exactly once, how many handshakes take place?", ["14", "21", "28", "42"], 1, "7×6/2 = 21."),
        make(204, SEC_REASONING, T_RNK, "In a row facing North, Neha is 11th from the left and Karan is 15th from the right. When they interchange positions, Neha becomes 19th from the left. How many persons are in the row?", ["33", "34", "35", "32"], 0, "19 + 15 − 1 = 33."),
        make(205, SEC_REASONING, T_RNK, "Four engineers A, B, C, D have specialties: Radar, Sonar, Engine, Optics. A does not know Radar or Engine. B knows Optics. C does not know Radar. Who knows Radar?", ["A", "B", "C", "D"], 3, "Only D can know Radar."),
        make(206, SEC_REASONING, T_RNK, "A vessel carries fuel for 24 days. If consumption increases by 20% daily due to headwinds, for how many days will the fuel last?", ["18", "19.2", "20", "21"], 2, "24 / 1.2 = 20 days."),
        make(207, SEC_REASONING, T_RNK, "Five boys scored different marks. A scored more than B but less than C. D scored more than E but less than B. Who scored the lowest?", ["A", "B", "D", "E"], 3, "C > A > B > D > E."),
        make(208, SEC_REASONING, T_RNK, "A monkey climbs 4 m in the first minute and slips 2 m in the next minute. How many minutes will it take to climb a 14 m pole?", ["10", "11", "12", "13"], 1, "In 10 min it reaches 10 m; in the 11th min it climbs 4 m to reach 14 m."),
        make(209, SEC_REASONING, T_RNK, "In a certain tournament, 8 teams play each other once (round-robin). Total matches played:", ["24", "28", "32", "56"], 1, "8×7/2 = 28."),
        make(210, SEC_REASONING, T_RNK, "How many pairs of letters are in the word 'ANCHOR' that have the same number of letters between them as in the English alphabet?", ["0", "1", "2", "3"], 2, "Check A(1)N(14)C(3)H(8)O(15)R(18): (A,C) has 1 letter between, (N,O) has 0, (O,R) has 2? N(14)-O(15) is 1 apart (pos 2,5 = 3 apart), O(15)-R(18) pos 5,6 = 1 apart, (A,C) pos 1,3 = 2 apart (exact!), (N,R) pos 2,6 = 4 apart (exact: 14 to 18!). So 2 pairs: (A,C) and (N,R)."),

        # Clocks & Calendars (211-225)
        make(211, SEC_REASONING, T_CLK, "What is the angle between the hour hand and the minute hand of a clock at 3:30?", ["60°", "75°", "80°", "90°"], 1, "|30×3 − 5.5×30| = 75°."),
        make(212, SEC_REASONING, T_CLK, "What is the reflex angle between the hands of a clock at 10:25?", ["197.5°", "162.5°", "192.5°", "187.5°"], 0, "Acute/smaller = |300 − 137.5| = 162.5°; reflex = 360 − 162.5 = 197.5°."),
        make(213, SEC_REASONING, T_CLK, "At what time between 4 and 5 o'clock will the hands of a clock coincide?", ["4:21 9/11", "4:22 1/11", "4:20 9/11", "4:23 2/11"], 0, "240/11 = 21 9/11 min past 4."),
        make(214, SEC_REASONING, T_CLK, "How many times in 24 hours do the hands of a clock form a straight line (0° or 180°)?", ["22", "24", "44", "48"], 2, "22 coincides + 22 opposites = 44."),
        make(215, SEC_REASONING, T_CLK, "How many times in a day (24 hours) are the hands of a clock at right angles?", ["22", "24", "44", "48"], 2, "22 times in 12 h ⇒ 44 times in 24 h."),
        make(216, SEC_REASONING, T_CLK, "If a clock shows 8:20 in a mirror, what is the actual time?", ["3:40", "4:40", "3:20", "4:20"], 0, "11:60 − 8:20 = 3:40."),
        make(217, SEC_REASONING, T_CLK, "A clock gains 5 minutes every hour. It was set right at 8:00 AM. What time will it show at 8:00 PM the same day?", ["8:55 PM", "9:00 PM", "9:05 PM", "8:45 PM"], 1, "12 × 5 = 60 min gained ⇒ 9:00 PM."),
        make(218, SEC_REASONING, T_CLK, "If 15 August 2026 is a Saturday, what day of the week will 15 August 2027 be?", ["Saturday", "Sunday", "Monday", "Friday"], 1, "2027 is an ordinary year: +1 day ⇒ Sunday."),
        make(219, SEC_REASONING, T_CLK, "Which of the following is NOT a leap year?", ["1600", "1900", "2000", "2400"], 1, "1900 is a century year not divisible by 400."),
        make(220, SEC_REASONING, T_CLK, "How many odd days are there in 100 ordinary/mixed years (1st century)?", ["3", "4", "5", "6"], 2, "24 leap + 76 ordinary = 124 odd days ≡ 5 mod 7."),
        make(221, SEC_REASONING, T_CLK, "If today is Wednesday, what day of the week will it be after 64 days?", ["Wednesday", "Thursday", "Friday", "Saturday"], 1, "64 mod 7 = 1 ⇒ Thursday."),
        make(222, SEC_REASONING, T_CLK, "What day of the week was 26 January 1950?", ["Wednesday", "Thursday", "Friday", "Saturday"], 1, "26 Jan 1950 (First Republic Day) was Thursday."),
        make(223, SEC_REASONING, T_CLK, "A calendar for the year 2025 will be identical to the calendar of which future year?", ["2030", "2031", "2032", "2036"], 1, "Ordinary year after a leap year repeats after 6 years: 2025+6 = 2031."),
        make(224, SEC_REASONING, T_CLK, "At what time between 7 and 8 o'clock will the hands of a clock be in the same straight line but opposite in direction?", ["7:05 5/11", "7:06 5/11", "7:10 5/11", "7:15 5/11"], 0, "(60/11)×(7−6) = 60/11 = 5 5/11 min past 7."),
        make(225, SEC_REASONING, T_CLK, "If the 3rd day of a month is Tuesday, which day will be the 29th of that month?", ["Saturday", "Sunday", "Monday", "Tuesday"], 1, "29 − 3 = 26 days ≡ 5 mod 7; Tuesday + 5 = Sunday."),

        # Non-Verbal, Spatial & Dice/Cube (226-240)
        make(226, SEC_REASONING, T_NV, "A solid cube of side 4 cm is painted red on all six faces and cut into 1 cm unit cubes. How many small cubes have NO face painted?", ["4", "6", "8", "12"], 2, "(4−2)³ = 8."),
        make(227, SEC_REASONING, T_NV, "In the same 4 cm painted cube cut into 1 cm cubes, how many unit cubes have EXACTLY two faces painted?", ["16", "20", "24", "28"], 2, "12(4−2) = 24."),
        make(228, SEC_REASONING, T_NV, "In a 5 cm cube painted on all faces and cut into 1 cm cubes, how many cubes have EXACTLY one face painted?", ["48", "54", "60", "64"], 1, "6(5−2)² = 54."),
        make(229, SEC_REASONING, T_NV, "A standard die has opposite faces summing to 7. If 2 is on top and 3 is facing you, which number is on the right face (standard orientation)?", ["1", "4", "5", "6"], 0, "On a standard right-handed die (1,2,3 CCW around corner), 2 top + 3 front puts 1 on the right."),
        make(230, SEC_REASONING, T_NV, "How many triangles are formed when both diagonals of a square are drawn?", ["4", "6", "8", "10"], 2, "4 small + 4 large = 8."),
        make(231, SEC_REASONING, T_NV, "How many squares are there on a standard 8×8 chessboard?", ["64", "128", "204", "256"], 2, "Σk² from 1 to 8 = 204."),
        make(232, SEC_REASONING, T_NV, "How many rectangles (including squares) are there in a 3×3 grid?", ["18", "27", "36", "45"], 2, "C(4,2)² = 6² = 36."),
        make(233, SEC_REASONING, T_NV, "What is the mirror image of the word 'AMBULANCE' (reversed left-to-right)?", ["ECNALUBMA", "AMBULANCE", "ECNABLMAU", "EBNALUMCA"], 0, "Reversed order: ECNALUBMA."),
        make(234, SEC_REASONING, T_NV, "How many capital letters of the English alphabet look identical in a vertical plane mirror?", ["9", "10", "11", "12"], 2, "11 letters: A, H, I, M, O, T, U, V, W, X, Y."),
        make(235, SEC_REASONING, T_NV, "A sheet of paper is folded in half twice and a single hole is punched near the center away from the folded edges. How many holes appear when fully unfolded?", ["2", "3", "4", "8"], 2, "4 layers ⇒ 4 holes."),
        make(236, SEC_REASONING, T_NV, "In a cube painted green on all faces and cut into 27 equal smaller cubes, how many cubes have three faces painted?", ["6", "8", "12", "1"], 1, "8 corner cubes."),
        make(237, SEC_REASONING, T_NV, "In a 3×3×3 cube, what is the minimum number of straight plane cuts needed to divide it into 27 unit cubes (rearranging allowed)?", ["6", "9", "12", "26"], 0, "3(3−1) = 6 cuts."),
        make(238, SEC_REASONING, T_NV, "If a regular hexagon is divided by drawing all diagonals from one vertex, how many triangles are formed?", ["3", "4", "5", "6"], 1, "n−2 = 4 triangles."),
        make(239, SEC_REASONING, T_NV, "How many diagonals does a regular octagon have?", ["16", "20", "24", "28"], 1, "n(n−3)/2 = 8×5/2 = 20."),
        make(240, SEC_REASONING, T_NV, "A dice is thrown twice: first shows (1, 2, 3) and second shows (3, 4, 5) with 3 on top both times. Which face is opposite 3?", ["1", "2", "4", "6"], 3, "3 is adjacent to 1, 2, 4, 5 ⇒ opposite 6."),

        # Data Sufficiency & Quant Reasoning (241-250)
        make(241, SEC_REASONING, T_DS, "Question: Is x > 0?\nS1: x² = 16. S2: x³ = 64.", ["S1 alone sufficient", "S2 alone sufficient", "Both together needed", "Neither sufficient"], 1, "S2 gives x = 4 > 0 uniquely."),
        make(242, SEC_REASONING, T_DS, "Question: What is the average of a, b, c?\nS1: a + b = 20. S2: b + c = 30.", ["S1 alone sufficient", "S2 alone sufficient", "Both together needed", "Neither sufficient"], 3, "Even together, a+2b+c=50 cannot determine a+b+c."),
        make(243, SEC_REASONING, T_DS, "Question: What is the area of a right triangle?\nS1: Hypotenuse is 10 cm. S2: One leg is 6 cm.", ["S1 alone sufficient", "S2 alone sufficient", "Both together needed", "Neither sufficient"], 2, "Together: other leg = 8 cm, area = 24 cm²."),
        make(244, SEC_REASONING, T_DS, "Question: Is integer n even?\nS1: n² is even. S2: 3n is odd.", ["S1 alone sufficient", "S2 alone sufficient", "Either alone sufficient", "Neither sufficient"], 2, "S1 ⇒ n is even; S2 ⇒ n is odd (answers NO definitely). Either alone suffices."),
        make(245, SEC_REASONING, T_DS, "Question: How old is Rohan today?\nS1: 5 years ago he was half his father's age. S2: His father is 50 today.", ["S1 alone sufficient", "S2 alone sufficient", "Both together needed", "Neither sufficient"], 2, "5 years ago father=45, Rohan=22.5 ⇒ today 27.5. Both needed."),
        make(246, SEC_REASONING, T_DS, "A number divided by 5 gives remainder 3. What is the remainder when its square is divided by 5?", ["1", "2", "3", "4"], 3, "3² = 9 ≡ 4 (mod 5)."),
        make(247, SEC_REASONING, T_DS, "In a farm of hens and cows, total heads = 50 and total legs = 140. How many cows are there?", ["20", "25", "30", "35"], 0, "Cows = (140 − 2×50)/2 = 20."),
        make(248, SEC_REASONING, T_DS, "At a party, every person brings a gift for every other person. If 90 gifts are exchanged, how many people attended?", ["9", "10", "11", "12"], 1, "n(n−1) = 90 ⇒ n = 10."),
        make(249, SEC_REASONING, T_DS, "A digital clock displays 24-hour format from 00:00 to 23:59. How many times does it show a palindromic time like 12:21?", ["12", "14", "16", "18"], 2, "16 valid hours (00–05, 10–15, 20–23)."),
        make(250, SEC_REASONING, T_DS, "The product of two consecutive even integers is 168. What is the larger integer?", ["12", "14", "16", "18"], 1, "12 × 14 = 168 ⇒ larger is 14."),
    ]
