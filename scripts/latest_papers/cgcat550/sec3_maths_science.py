"""Section 3: General Science & Maths Aptitude (Q251-Q450) for CGCAT 550-Q Advanced Practice Paper."""

from .sec1_english import make

SEC_MATHS = "Maths Aptitude"
SEC_SCIENCE = "General Science"


def get_maths_science():
    di_passage = (
        "Quarterly Fuel Log (in kilolitres, kL) — "
        "Vessel Alpha: Q1=120, Q2=140, Q3=150, Q4=130. "
        "Vessel Beta: Q1=100, Q2=110, Q3=120, Q4=150. "
        "Vessel Gamma: Q1=80, Q2=90, Q3=100, Q4=90."
    )
    T_PR = "Percentage, Ratio & Average"
    T_PL = "Profit & Loss, SI & CI"
    T_TW = "Time, Work, Speed & Boats"
    T_NS = "Number System & Algebra"
    T_GM = "Geometry & Mensuration"
    T_TR = "Trigonometry & Heights"
    T_PB = "Probability, P&C & Statistics"
    T_DI = "Data Interpretation"

    T_PHY1 = "Physics: Mechanics & Energy"
    T_PHY2 = "Physics: Electricity, Optics, Heat & Waves"
    T_CH1 = "Chemistry: Atomic Structure & Bonding"
    T_CH2 = "Chemistry: Reactions, Acids & Metals"
    T_BIO1 = "Biology: Cell, Body & Health"
    T_BIO2 = "Biology: Genetics & Ecology"

    maths = [
        # Percentage, Ratio, Proportion & Average (251-262)
        make(251, SEC_MATHS, T_PR, "If A's salary is 25% more than B's, by what percentage is B's salary less than A's?", ["16%", "20%", "22.5%", "25%"], 1, "25/125 × 100 = 20%."),
        make(252, SEC_MATHS, T_PR, "The price of fuel rises by 20%. By what percent must a vessel reduce consumption so expenditure stays unchanged?", ["16.67%", "18%", "20%", "25%"], 0, "20/120 × 100 = 16.67%."),
        make(253, SEC_MATHS, T_PR, "In an examination, a candidate must score 40% to pass. He gets 178 marks and fails by 22 marks. What are the maximum marks?", ["450", "480", "500", "550"], 2, "40% = 200 ⇒ Max = 500."),
        make(254, SEC_MATHS, T_PR, "If the population of a town increases by 10% in the first year and decreases by 10% in the second year, what is the net percentage change?", ["No change", "1% increase", "1% decrease", "2% decrease"], 2, "1.1 × 0.9 = 0.99 ⇒ 1% decrease."),
        make(255, SEC_MATHS, T_PR, "If x : y = 3 : 4 and y : z = 5 : 7, find x : y : z.", ["15:20:28", "12:16:28", "15:21:28", "9:12:14"], 0, "LCM(4,5)=20 ⇒ 15:20:28."),
        make(256, SEC_MATHS, T_PR, "Rs. 1,200 is divided among A, B, and C in the ratio 2 : 3 : 5. What is C's share?", ["Rs. 480", "Rs. 540", "Rs. 600", "Rs. 720"], 2, "(5/10) × 1200 = Rs. 600."),
        make(257, SEC_MATHS, T_PR, "Find the mean proportional between 16 and 36.", ["22", "24", "26", "28"], 1, "√(16×36) = 4×6 = 24."),
        make(258, SEC_MATHS, T_PR, "Two numbers are in the ratio 5 : 7. If 9 is subtracted from each, the ratio becomes 2 : 3. Find the larger number.", ["49", "56", "63", "70"], 2, "(5k−9)/(7k−9) = 2/3 ⇒ k=9 ⇒ larger = 63."),
        make(259, SEC_MATHS, T_PR, "The average of 11 consecutive integers is 25. What is the largest integer?", ["29", "30", "31", "32"], 1, "Middle is 25; largest = 25 + 5 = 30."),
        make(260, SEC_MATHS, T_PR, "The average weight of 8 sailors increases by 1.5 kg when a new sailor replaces one weighing 65 kg. What is the weight of the new sailor?", ["74 kg", "75 kg", "77 kg", "79 kg"], 2, "65 + 8×1.5 = 77 kg."),
        make(261, SEC_MATHS, T_PR, "A student's marks were wrongly entered as 83 instead of 63, raising the class average by 0.5. How many students are in the class?", ["30", "35", "40", "45"], 2, "20 / 0.5 = 40 students."),
        make(262, SEC_MATHS, T_PR, "In a mixture of 60 litres, milk and water are in the ratio 2 : 1. How much water must be added to make the ratio 1 : 2?", ["40 L", "50 L", "60 L", "70 L"], 2, "Milk=40, water=20. Need water=80 ⇒ add 60 L."),

        # Profit & Loss, SI & CI (263-274)
        make(263, SEC_MATHS, T_PL, "By selling an article for Rs. 540, a shopkeeper loses 10%. At what price must he sell it to gain 20%?", ["Rs. 660", "Rs. 700", "Rs. 720", "Rs. 750"], 2, "CP = 600 ⇒ SP = 720."),
        make(264, SEC_MATHS, T_PL, "If the cost price of 15 pens equals the selling price of 12 pens, find the profit percentage.", ["20%", "25%", "30%", "33.33%"], 1, "(15−12)/12 × 100 = 25%."),
        make(265, SEC_MATHS, T_PL, "Successive discounts of 20% and 10% are equivalent to a single discount of:", ["26%", "28%", "30%", "32%"], 1, "20 + 10 − 2 = 28%."),
        make(266, SEC_MATHS, T_PL, "A trader marks goods 40% above cost price and allows a 20% discount. What is his net profit percentage?", ["10%", "12%", "15%", "16%"], 1, "1.4 × 0.8 = 1.12 ⇒ 12% profit."),
        make(267, SEC_MATHS, T_PL, "A dishonest dealer sells rice at cost price but uses a 900 g weight for a 1 kg mark. What is his profit percentage?", ["10%", "11.11%", "12.5%", "9.09%"], 1, "(100/900) × 100 = 11.11%."),
        make(268, SEC_MATHS, T_PL, "A sum triples itself in 16 years at simple interest. What is the annual rate of interest?", ["10%", "12%", "12.5%", "15%"], 2, "200/16 = 12.5%."),
        make(269, SEC_MATHS, T_PL, "Find the simple interest on Rs. 4,500 at 8% per annum for 2 years 6 months.", ["Rs. 800", "Rs. 850", "Rs. 900", "Rs. 950"], 2, "4500 × 8 × 2.5 / 100 = Rs. 900."),
        make(270, SEC_MATHS, T_PL, "What is the difference between CI and SI on Rs. 10,000 at 10% per annum for 2 years?", ["Rs. 50", "Rs. 100", "Rs. 150", "Rs. 200"], 1, "P(R/100)² = 10000 × 0.01 = Rs. 100."),
        make(271, SEC_MATHS, T_PL, "A sum amounts to Rs. 4,840 in 2 years and Rs. 5,324 in 3 years at compound interest compounded annually. Find the rate of interest.", ["8%", "9%", "10%", "12%"], 2, "(5324−4840)/4840 = 484/4840 = 10%."),
        make(272, SEC_MATHS, T_PL, "At compound interest, a sum doubles in 5 years. In how many years will it become 8 times itself?", ["12 years", "15 years", "20 years", "25 years"], 1, "2³ = 8 ⇒ 3 × 5 = 15 years."),
        make(273, SEC_MATHS, T_PL, "Find the compound interest on Rs. 8,000 for 1 year at 10% p.a. compounded half-yearly.", ["Rs. 800", "Rs. 820", "Rs. 840", "Rs. 880"], 1, "5% twice: 8000×(1.05² − 1) = Rs. 820."),
        make(274, SEC_MATHS, T_PL, "If CI − SI for 3 years on a sum at 10% p.a. is Rs. 155, find the principal.", ["Rs. 4,500", "Rs. 5,000", "Rs. 5,500", "Rs. 6,000"], 1, "P × 0.031 = 155 ⇒ P = Rs. 5,000."),

        # Time, Work, Speed, Boats (275-286)
        make(275, SEC_MATHS, T_TW, "A can complete a job in 12 days and B in 18 days. Working together, in how many days will they finish it?", ["6.8 days", "7.2 days", "7.5 days", "8 days"], 1, "36 / (3+2) = 7.2 days."),
        make(276, SEC_MATHS, T_TW, "A and B together finish a work in 10 days; A alone takes 15 days. How long does B alone take?", ["20 days", "25 days", "30 days", "35 days"], 2, "1/10 − 1/15 = 1/30 ⇒ 30 days."),
        make(277, SEC_MATHS, T_TW, "12 men can build a wall in 15 days working 8 hours/day. How many men are needed to finish it in 10 days working 9 hours/day?", ["14", "16", "18", "20"], 1, "(12×15×8)/(10×9) = 16 men."),
        make(278, SEC_MATHS, T_TW, "A tap fills a tank in 6 hours and another empties it in 10 hours. If both are opened together, in how many hours will the tank fill?", ["12 h", "15 h", "16 h", "18 h"], 1, "1/6 − 1/10 = 2/30 = 1/15 ⇒ 15 h."),
        make(279, SEC_MATHS, T_TW, "A is twice as efficient as B. Together they finish a task in 14 days. How long will A alone take?", ["18 days", "21 days", "24 days", "28 days"], 1, "(3 × 14) / 2 = 21 days."),
        make(280, SEC_MATHS, T_TW, "Convert a speed of 72 km/h into m/s.", ["18 m/s", "20 m/s", "22 m/s", "25 m/s"], 1, "72 × 5/18 = 20 m/s."),
        make(281, SEC_MATHS, T_TW, "A train 180 m long crosses a telegraph post in 9 seconds. What is its speed in km/h?", ["64 km/h", "68 km/h", "72 km/h", "76 km/h"], 2, "20 m/s × 18/5 = 72 km/h."),
        make(282, SEC_MATHS, T_TW, "Two trains 140 m and 160 m long run in opposite directions at 50 km/h and 40 km/h. How long will they take to cross each other?", ["10 s", "12 s", "15 s", "18 s"], 1, "Rel speed = 90 km/h = 25 m/s ⇒ 300/25 = 12 s."),
        make(283, SEC_MATHS, T_TW, "A boat travels downstream at 18 km/h and upstream at 12 km/h. Find the speed of the boat in still water and the stream speed.", ["15 & 3 km/h", "14 & 4 km/h", "16 & 2 km/h", "15 & 2 km/h"], 0, "B = 15, S = 3 km/h."),
        make(284, SEC_MATHS, T_TW, "Going to a port at 40 km/h and returning at 60 km/h along the same route, what is the average speed for the round trip?", ["45 km/h", "48 km/h", "50 km/h", "52 km/h"], 1, "2×40×60/100 = 48 km/h."),
        make(285, SEC_MATHS, T_TW, "Walking at 3/4 of his usual speed, a cadet is 20 minutes late. What is his usual travel time?", ["45 min", "50 min", "60 min", "75 min"], 2, "(1/3)T = 20 ⇒ T = 60 min."),
        make(286, SEC_MATHS, T_TW, "A patrol boat covers 48 km downstream in 3 hours and returns in 4 hours. Find the speed of the current.", ["1 km/h", "2 km/h", "3 km/h", "4 km/h"], 1, "D=16, U=12 ⇒ S = (16−12)/2 = 2 km/h."),

        # Number System, HCF/LCM & Algebra (287-301)
        make(287, SEC_MATHS, T_NS, "Find the HCF and LCM of 12, 18, and 24.", ["6 and 72", "6 and 48", "3 and 72", "12 and 72"], 0, "HCF = 6, LCM = 72."),
        make(288, SEC_MATHS, T_NS, "The product of two numbers is 2160 and their HCF is 12. How many pairs of such numbers exist?", ["1", "2", "3", "4"], 1, "ab = 2160/144 = 15 ⇒ coprime pairs (1,15), (3,5) = 2 pairs."),
        make(289, SEC_MATHS, T_NS, "Find the smallest number which when divided by 12, 15, and 20 leaves a remainder of 4 in each case.", ["56", "60", "64", "72"], 2, "LCM(12,15,20)+4 = 60+4 = 64."),
        make(290, SEC_MATHS, T_NS, "If 4ˣ = 64 and 3ʸ = 81, find x + y.", ["6", "7", "8", "9"], 1, "x = 3, y = 4 ⇒ x+y = 7."),
        make(291, SEC_MATHS, T_NS, "What is the remainder when 2³¹ is divided by 5?", ["1", "2", "3", "4"], 2, "2⁴ ≡ 1 (mod 5); 31 ≡ 3 mod 4 ⇒ 2³ = 8 ≡ 3."),
        make(292, SEC_MATHS, T_NS, "If x + 1/x = 5, find the value of x² + 1/x².", ["21", "23", "25", "27"], 1, "5² − 2 = 23."),
        make(293, SEC_MATHS, T_NS, "If x − 1/x = 3, find x³ − 1/x³.", ["27", "30", "36", "39"], 2, "3³ + 3×3 = 36."),
        make(294, SEC_MATHS, T_NS, "For what value of k does the quadratic equation x² − 6x + k = 0 have equal roots?", ["6", "8", "9", "12"], 2, "b²−4ac = 0 ⇒ 36−4k = 0 ⇒ k = 9."),
        make(295, SEC_MATHS, T_NS, "If α and β are the roots of x² − 7x + 12 = 0, find α² + β².", ["24", "25", "29", "49"], 1, "7² − 2×12 = 25."),
        make(296, SEC_MATHS, T_NS, "Solve for x: (2x − 3)/5 = (x + 1)/3", ["12", "14", "15", "18"], 1, "6x−9 = 5x+5 ⇒ x = 14."),
        make(297, SEC_MATHS, T_NS, "If a + b = 10 and ab = 21, find |a − b|.", ["2", "3", "4", "5"], 2, "√(100−84) = 4."),
        make(298, SEC_MATHS, T_NS, "Sum of the first 20 natural numbers is:", ["190", "200", "210", "220"], 2, "20×21/2 = 210."),
        make(299, SEC_MATHS, T_NS, "Find the 10th term of the AP: 5, 9, 13, 17, ...", ["39", "41", "43", "45"], 1, "5 + 9×4 = 41."),
        make(300, SEC_MATHS, T_NS, "Find the sum of an infinite GP with first term a = 6 and common ratio r = 1/3.", ["8", "9", "10", "12"], 1, "6 / (1−1/3) = 9."),
        make(301, SEC_MATHS, T_NS, "If log₁₀(2) ≈ 0.3010, then log₁₀(80) is approximately:", ["1.6020", "1.9030", "2.1030", "1.8030"], 1, "log(8) + log(10) = 3×0.3010 + 1 = 1.9030."),

        # Geometry & Mensuration (302-316)
        make(302, SEC_MATHS, T_GM, "Find the sum of all interior angles of a regular heptagon (7 sides).", ["720°", "900°", "1080°", "1260°"], 1, "(7−2)×180° = 900°."),
        make(303, SEC_MATHS, T_GM, "Each exterior angle of a regular polygon is 45°. How many sides does it have?", ["6", "7", "8", "9"], 2, "360/45 = 8 sides."),
        make(304, SEC_MATHS, T_GM, "In a right-angled triangle, the legs are 9 cm and 12 cm. Find the length of the altitude to the hypotenuse.", ["6.4 cm", "7.2 cm", "7.5 cm", "8.0 cm"], 1, "(9×12)/15 = 7.2 cm."),
        make(305, SEC_MATHS, T_GM, "Two similar triangles have sides in the ratio 3 : 5. What is the ratio of their areas?", ["3 : 5", "6 : 10", "9 : 25", "27 : 125"], 2, "Ratio of areas = 3² : 5² = 9 : 25."),
        make(306, SEC_MATHS, T_GM, "The angle subtended by an arc at the centre of a circle is 110°. What is the angle subtended by the same arc at any point on the remaining circumference?", ["45°", "55°", "65°", "110°"], 1, "Half the central angle: 55°."),
        make(307, SEC_MATHS, T_GM, "From an external point P, a tangent PT = 12 cm is drawn to a circle of radius 5 cm. Find the distance OP from the centre.", ["11 cm", "13 cm", "14 cm", "17 cm"], 1, "√(12²+5²) = 13 cm."),
        make(308, SEC_MATHS, T_GM, "The area of an equilateral triangle of side 6 cm is:", ["6√3 cm²", "9√3 cm²", "12√3 cm²", "18√3 cm²"], 1, "(√3/4)×36 = 9√3 cm²."),
        make(309, SEC_MATHS, T_GM, "A chord of length 16 cm is at a distance of 6 cm from the centre of a circle. Find the radius of the circle.", ["8 cm", "10 cm", "12 cm", "14 cm"], 1, "√(8²+6²) = 10 cm."),
        make(310, SEC_MATHS, T_GM, "If the radius of a circle is increased by 50%, by what percentage does its area increase?", ["50%", "100%", "125%", "150%"], 2, "1.5² − 1 = 1.25 ⇒ 125%."),
        make(311, SEC_MATHS, T_GM, "Find the curved surface area of a right circular cylinder of radius 7 cm and height 10 cm (π = 22/7).", ["220 cm²", "440 cm²", "660 cm²", "770 cm²"], 1, "2×(22/7)×7×10 = 440 cm²."),
        make(312, SEC_MATHS, T_GM, "Find the volume of a cone of radius 6 cm and height 14 cm (π = 22/7).", ["484 cm³", "528 cm³", "572 cm³", "616 cm³"], 1, "(1/3)×(22/7)×36×14 = 528 cm³."),
        make(313, SEC_MATHS, T_GM, "A solid metallic sphere of radius 6 cm is melted and recast into smaller spheres of radius 2 cm. How many small spheres are formed?", ["9", "18", "27", "36"], 2, "(6/2)³ = 27."),
        make(314, SEC_MATHS, T_GM, "Find the length of the longest pole that can fit inside a room of dimensions 12 m × 9 m × 8 m.", ["15 m", "16 m", "17 m", "19 m"], 2, "√(144+81+64) = √289 = 17 m."),
        make(315, SEC_MATHS, T_GM, "If the diagonals of a rhombus are 16 cm and 12 cm, find its perimeter.", ["36 cm", "40 cm", "44 cm", "48 cm"], 1, "Side = √(8²+6²) = 10 ⇒ P = 40 cm."),
        make(316, SEC_MATHS, T_GM, "The total surface area of a hemisphere of radius 7 cm is (π = 22/7):", ["308 cm²", "462 cm²", "616 cm²", "539 cm²"], 1, "3πr² = 3×22×7 = 462 cm²."),

        # Trigonometry (317-328)
        make(317, SEC_MATHS, T_TR, "If sin θ = 3/5 and θ is acute, find tan θ.", ["3/4", "4/3", "4/5", "5/3"], 0, "cos θ = 4/5 ⇒ tan θ = 3/4."),
        make(318, SEC_MATHS, T_TR, "Evaluate: sin²(35°) + sin²(55°).", ["0", "1/2", "1", "2"], 2, "sin²(35°) + cos²(35°) = 1."),
        make(319, SEC_MATHS, T_TR, "If tan θ + cot θ = 2, find tan² θ + cot² θ.", ["2", "4", "6", "8"], 0, "2² − 2 = 2."),
        make(320, SEC_MATHS, T_TR, "Evaluate: sec²(60°) − tan²(60°).", ["0", "1", "2", "3"], 1, "Identity: sec²θ − tan²θ = 1."),
        make(321, SEC_MATHS, T_TR, "If cos θ = 12/13 (acute), find (1 + sin θ) / cos θ.", ["3/2", "2/3", "5/2", "13/12"], 0, "(1 + 5/13)/(12/13) = 18/12 = 3/2."),
        make(322, SEC_MATHS, T_TR, "A 10 m ladder leans against a wall making an angle of 60° with the ground. How far is the foot of the ladder from the wall?", ["5 m", "5√3 m", "10√3 m", "8 m"], 0, "10 cos 60° = 5 m."),
        make(323, SEC_MATHS, T_TR, "From the top of a 50 m lighthouse, the angle of depression of a boat is 30°. Find the boat's distance from the lighthouse base.", ["50 m", "50√3 m", "50/√3 m", "100 m"], 1, "50 cot 30° = 50√3 m."),
        make(324, SEC_MATHS, T_TR, "When the sun's altitude changes from 45° to 30°, the shadow of a tower increases by 10 m. Find the height of the tower.", ["10/(√3−1) m", "10√3 m", "10(√3−1) m", "20 m"], 0, "h(√3 − 1) = 10 ⇒ h = 10/(√3 − 1) m."),
        make(325, SEC_MATHS, T_TR, "Simplify: (1 − cos² θ) × cosec² θ.", ["0", "1", "tan² θ", "sin² θ"], 1, "sin²θ × cosec²θ = 1."),
        make(326, SEC_MATHS, T_TR, "Find the value of tan 15° (using tan(45° − 30°)).", ["2 − √3", "2 + √3", "√3 − 1", "1/√3"], 0, "tan 15° = 2 − √3."),
        make(327, SEC_MATHS, T_TR, "Maximum value of 3 sin θ + 4 cos θ is:", ["4", "5", "7", "√7"], 1, "√(3²+4²) = 5."),
        make(328, SEC_MATHS, T_TR, "If sin(A − B) = 1/2 and cos(A + B) = 1/2 (acute), find angle A.", ["30°", "45°", "60°", "75°"], 1, "A−B=30°, A+B=60° ⇒ A = 45°."),

        # Probability, P&C, Stats (329-340)
        make(329, SEC_MATHS, T_PB, "Two fair coins are tossed simultaneously. What is the probability of getting at least one head?", ["1/4", "1/2", "3/4", "1"], 2, "1 − P(TT) = 3/4."),
        make(330, SEC_MATHS, T_PB, "A single fair die is thrown. Find the probability of getting a prime number.", ["1/3", "1/2", "2/3", "1/6"], 1, "Primes {2,3,5}: 3/6 = 1/2."),
        make(331, SEC_MATHS, T_PB, "Two dice are rolled together. What is the probability that the sum of faces is 8?", ["1/9", "5/36", "1/6", "7/36"], 1, "5 favourable outcomes / 36."),
        make(332, SEC_MATHS, T_PB, "One card is drawn at random from a standard 52-card deck. Find the probability it is a King or a Heart.", ["4/13", "17/52", "1/4", "1/13"], 0, "(4 + 13 − 1)/52 = 16/52 = 4/13."),
        make(333, SEC_MATHS, T_PB, "A bag contains 4 red and 6 blue balls. Two balls are drawn without replacement. What is the probability both are red?", ["2/15", "4/25", "1/5", "6/45"], 0, "(4/10)×(3/9) = 12/90 = 2/15."),
        make(334, SEC_MATHS, T_PB, "In how many ways can the letters of the word 'COAST' be arranged?", ["60", "100", "120", "240"], 2, "5! = 120."),
        make(335, SEC_MATHS, T_PB, "How many distinct permutations exist for the letters of the word 'RADAR'?", ["20", "30", "60", "120"], 1, "5! / (2!2!) = 30."),
        make(336, SEC_MATHS, T_PB, "In how many ways can a committee of 3 be chosen from 7 officers?", ["21", "35", "42", "210"], 1, "C(7,3) = 35."),
        make(337, SEC_MATHS, T_PB, "Find the median of the dataset: 12, 7, 19, 15, 22, 9, 14.", ["12", "14", "15", "19"], 1, "Sorted: 7, 9, 12, 14, 15, 19, 22 ⇒ median 14."),
        make(338, SEC_MATHS, T_PB, "If the mean of a dataset is 20 and the mode is 14, find the approximate median (empirical relation).", ["16", "17", "18", "19"], 2, "Mode ≈ 3·Median − 2·Mean ⇒ 14 = 3M − 40 ⇒ M = 18."),
        make(339, SEC_MATHS, T_PB, "Find the variance of the numbers 2, 4, 6, 8, 10.", ["6", "8", "10", "12"], 1, "Mean=6; Σ(x−6)²/5 = (16+4+0+4+16)/5 = 8."),
        make(340, SEC_MATHS, T_PB, "If P(A) = 0.4, P(B) = 0.5, and A, B are independent events, find P(A ∪ B).", ["0.60", "0.70", "0.80", "0.90"], 1, "0.4 + 0.5 − 0.2 = 0.70."),

        # Data Interpretation (341-350)
        make(341, SEC_MATHS, T_DI, "What is the total annual fuel consumption of Vessel Alpha?", ["520 kL", "540 kL", "560 kL", "580 kL"], 1, "120+140+150+130 = 540 kL.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(342, SEC_MATHS, T_DI, "In which quarter was the combined consumption of all three vessels highest?", ["Q1", "Q2", "Q3", "Q4"], 2, "Q1=300, Q2=340, Q3=370, Q4=370 (Q3 and Q4 tie at 370 kL).", di_passage, "Fleet Fuel Log (Q341–Q350)", review=True, reason="Both Q3 (150+120+100=370) and Q4 (130+150+90=370) tie for highest."),
        make(343, SEC_MATHS, T_DI, "What is the percentage increase in Vessel Beta's consumption from Q1 to Q4?", ["30%", "40%", "50%", "60%"], 2, "(150−100)/100 × 100 = 50%.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(344, SEC_MATHS, T_DI, "Find the ratio of Vessel Alpha's total consumption to Vessel Gamma's total consumption.", ["3 : 2", "4 : 3", "5 : 3", "2 : 1"], 0, "Alpha=540, Gamma=360 ⇒ 3 : 2.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(345, SEC_MATHS, T_DI, "What is the average quarterly consumption of Vessel Beta across the year?", ["115 kL", "120 kL", "125 kL", "130 kL"], 1, "(100+110+120+150)/4 = 120 kL.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(346, SEC_MATHS, T_DI, "If fuel costs Rs. 80 per litre, what is Vessel Gamma's Q1 fuel cost?", ["Rs. 64 lakh", "Rs. 6.4 lakh", "Rs. 72 lakh", "Rs. 80 lakh"], 0, "80 kL = 80,000 L × Rs. 80 = Rs. 64,00,000 = Rs. 64 lakh.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(347, SEC_MATHS, T_DI, "By what absolute amount does Alpha exceed Beta in Q3?", ["20 kL", "25 kL", "30 kL", "40 kL"], 2, "150 − 120 = 30 kL.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(348, SEC_MATHS, T_DI, "Across all vessels, Q2 total consumption is what percent of Q1 total consumption?", ["110%", "113.3%", "115%", "116.7%"], 1, "340/300 × 100 ≈ 113.3%.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(349, SEC_MATHS, T_DI, "If Q1 of next year increases by 10% for Alpha, what will its expected Q1 consumption be?", ["130 kL", "132 kL", "135 kL", "140 kL"], 1, "120 × 1.10 = 132 kL.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
        make(350, SEC_MATHS, T_DI, "What is the overall total fuel consumed by all three vessels in the entire year?", ["1,360 kL", "1,380 kL", "1,400 kL", "1,420 kL"], 1, "540 + 480 + 360 = 1,380 kL.", di_passage, "Fleet Fuel Log (Q341–Q350)"),
    ]

    science = [
        # Physics 1 (351-362)
        make(351, SEC_SCIENCE, T_PHY1, "A body of mass 4 kg accelerates from 2 m/s to 8 m/s in 3 s. What is the net force acting on it?", ["6 N", "8 N", "10 N", "12 N"], 1, "a = 2 m/s² ⇒ F = 4×2 = 8 N."),
        make(352, SEC_SCIENCE, T_PHY1, "The slope of a velocity-time graph represents:", ["Displacement", "Acceleration", "Momentum", "Jerk"], 1, "dv/dt = acceleration."),
        make(353, SEC_SCIENCE, T_PHY1, "If the distance between two masses is doubled, the gravitational force between them becomes:", ["Half", "One-fourth", "Double", "Four times"], 1, "Inverse-square law: 1/2² = 1/4."),
        make(354, SEC_SCIENCE, T_PHY1, "A bullet of mass 20 g moves at 200 m/s. What is its kinetic energy?", ["200 J", "400 J", "600 J", "800 J"], 1, "½ × 0.02 × 200² = 400 J."),
        make(355, SEC_SCIENCE, T_PHY1, "Which quantity remains conserved in an elastic collision?", ["Only kinetic energy", "Only linear momentum", "Both momentum and kinetic energy", "Velocity"], 2, "Both momentum and kinetic energy are conserved."),
        make(356, SEC_SCIENCE, T_PHY1, "What is the escape velocity from Earth's surface (approx.)?", ["7.9 km/s", "9.8 km/s", "11.2 km/s", "14.5 km/s"], 2, "Earth's escape velocity ≈ 11.2 km/s."),
        make(357, SEC_SCIENCE, T_PHY1, "A hydraulic lift works on the principle of:", ["Bernoulli's principle", "Archimedes' principle", "Pascal's law", "Boyle's law"], 2, "Pascal's law of equal pressure transmission."),
        make(358, SEC_SCIENCE, T_PHY1, "A ship floats higher in seawater than in river water because:", ["Seawater is colder", "Seawater has higher density", "Atmospheric pressure is higher at sea", "Gravity is weaker at sea"], 1, "Higher density means greater buoyant force per unit displaced volume."),
        make(359, SEC_SCIENCE, T_PHY1, "Which physical quantity has the SI unit 'watt-hour' (or kWh)?", ["Power", "Force", "Energy", "Momentum"], 2, "Power × time = Energy."),
        make(360, SEC_SCIENCE, T_PHY1, "The dimensional formula of Impulse is identical to that of:", ["Force", "Work", "Linear Momentum", "Power"], 2, "Impulse = change in linear momentum ([MLT⁻¹])."),
        make(361, SEC_SCIENCE, T_PHY1, "Two bodies of masses m and 4m have equal kinetic energies. What is the ratio of their linear momenta?", ["1 : 1", "1 : 2", "1 : 4", "2 : 1"], 1, "p = √(2mKE) ⇒ √1 : √4 = 1 : 2."),
        make(362, SEC_SCIENCE, T_PHY1, "At the highest point of a projectile's trajectory (ignoring air drag), which quantity is zero?", ["Horizontal velocity", "Vertical velocity", "Acceleration", "Total mechanical energy"], 1, "Vertical component v_y = 0 at the peak."),

        # Physics 2 (363-382)
        make(363, SEC_SCIENCE, T_PHY2, "Three resistors of 6 Ω each are connected in parallel. What is their equivalent resistance?", ["1 Ω", "2 Ω", "3 Ω", "18 Ω"], 1, "6 / 3 = 2 Ω."),
        make(364, SEC_SCIENCE, T_PHY2, "An electric heater rated 1000 W operates at 220 V for 5 hours. How many units (kWh) of energy does it consume?", ["2 kWh", "4 kWh", "5 kWh", "10 kWh"], 2, "1 kW × 5 h = 5 kWh."),
        make(365, SEC_SCIENCE, T_PHY2, "Which device works on the principle of electromagnetic induction?", ["Electric fuse", "Electric generator", "Dry cell", "Potentiometer"], 1, "Electric generators convert mechanical energy to electrical energy via EMI."),
        make(366, SEC_SCIENCE, T_PHY2, "A fuse wire should have:", ["High resistance, high melting point", "High resistance, low melting point", "Low resistance, high melting point", "Low resistance, low melting point"], 1, "Heats quickly and melts safely on overcurrent."),
        make(367, SEC_SCIENCE, T_PHY2, "Which mirror is used as a rear-view mirror in vehicles?", ["Plane mirror", "Concave mirror", "Convex mirror", "Parabolic mirror"], 2, "Convex mirrors provide a wide field of view with erect diminished images."),
        make(368, SEC_SCIENCE, T_PHY2, "Total internal reflection occurs when light travels from:", ["Rarer to denser medium, i < i_c", "Denser to rarer medium, i > i_c", "Rarer to denser medium, i > i_c", "Vacuum into glass at any angle"], 1, "Denser to rarer medium with angle of incidence > critical angle."),
        make(369, SEC_SCIENCE, T_PHY2, "The power of a lens is −2.5 D. What is its focal length and type?", ["−40 cm, concave", "+40 cm, convex", "−25 cm, concave", "+25 cm, convex"], 0, "f = 1/P = −0.4 m = −40 cm (concave)."),
        make(370, SEC_SCIENCE, T_PHY2, "Which defect of vision is corrected using a convex lens?", ["Myopia", "Hypermetropia", "Astigmatism", "Colour blindness"], 1, "Hypermetropia (farsightedness) uses a converging (convex) lens."),
        make(371, SEC_SCIENCE, T_PHY2, "Why does the sky appear blue during daytime?", ["Dispersion", "Total internal reflection", "Rayleigh scattering", "Diffraction"], 2, "Shorter blue wavelengths scatter more strongly."),
        make(372, SEC_SCIENCE, T_PHY2, "At what temperature are Celsius and Fahrenheit readings identical?", ["−32°", "−40°", "0°", "+40°"], 1, "−40 °C = −40 °F."),
        make(373, SEC_SCIENCE, T_PHY2, "Which mode of heat transfer requires NO material medium?", ["Conduction", "Convection", "Radiation", "Advection"], 2, "Radiation propagates as electromagnetic waves through vacuum."),
        make(374, SEC_SCIENCE, T_PHY2, "Sound waves in air are:", ["Transverse electromagnetic waves", "Longitudinal mechanical waves", "Transverse mechanical waves", "Stationary waves"], 1, "Longitudinal mechanical waves."),
        make(375, SEC_SCIENCE, T_PHY2, "Which electromagnetic wave has the highest frequency?", ["X-rays", "Ultraviolet", "Gamma rays", "Microwaves"], 2, "Gamma rays have the highest frequency/energy."),
        make(376, SEC_SCIENCE, T_PHY2, "The loudness of sound is primarily determined by its:", ["Frequency", "Amplitude", "Wavelength", "Speed"], 1, "Loudness scales with intensity (∝ amplitude²)."),
        make(377, SEC_SCIENCE, T_PHY2, "In Ohm's law, the slope of a V–I graph (V on y-axis) gives:", ["Conductance", "Resistance", "Power", "Resistivity"], 1, "R = V / I."),
        make(378, SEC_SCIENCE, T_PHY2, "Magnetic field lines inside a long current-carrying solenoid are:", ["Circular around axis", "Parallel and uniformly spaced", "Zero everywhere", "Radially outward"], 1, "Uniform magnetic field inside an ideal solenoid."),
        make(379, SEC_SCIENCE, T_PHY2, "SONAR used by naval ships relies on:", ["Infrasonic waves", "Ultrasonic waves", "Radio waves", "Microwaves"], 1, "Ultrasonic sound waves (>20 kHz)."),
        make(380, SEC_SCIENCE, T_PHY2, "A blackbody absorbs maximum radiation and is also a:", ["Poor emitter", "Best emitter", "Pure reflector", "Insulator"], 1, "Kirchhoff's law of thermal radiation."),
        make(381, SEC_SCIENCE, T_PHY2, "If the length of a uniform wire is doubled and radius halved, its resistance becomes:", ["2 times", "4 times", "8 times", "16 times"], 2, "R ∝ L/r² ⇒ 2 / (1/4) = 8 times."),
        make(382, SEC_SCIENCE, T_PHY2, "Which law states that induced EMF always opposes the change in magnetic flux that caused it?", ["Coulomb's law", "Lenz's law", "Ampere's law", "Snell's law"], 1, "Lenz's law."),

        # Chemistry 1 (383-392)
        make(383, SEC_SCIENCE, T_CH1, "Isotopes of an element have the same number of:", ["Neutrons", "Protons", "Mass number", "Nucleons"], 1, "Same atomic number (protons), different neutrons."),
        make(384, SEC_SCIENCE, T_CH1, "Who discovered the neutron in 1932?", ["J. J. Thomson", "Ernest Rutherford", "James Chadwick", "Niels Bohr"], 2, "James Chadwick."),
        make(385, SEC_SCIENCE, T_CH1, "Which element has the highest electronegativity on the Pauling scale?", ["Oxygen", "Nitrogen", "Fluorine", "Chlorine"], 2, "Fluorine (~3.98)."),
        make(386, SEC_SCIENCE, T_CH1, "Which type of bond is present in a sodium chloride (NaCl) crystal?", ["Covalent", "Ionic", "Metallic", "Hydrogen"], 1, "Ionic bond (Na⁺ and Cl⁻)."),
        make(387, SEC_SCIENCE, T_CH1, "How many valence electrons does a carbon atom possess?", ["2", "4", "6", "8"], 1, "Carbon (Z=6): 2, 4 ⇒ 4 valence electrons."),
        make(388, SEC_SCIENCE, T_CH1, "Which noble gas is commonly used in filling weather balloons alongside or instead of hydrogen (non-flammable)?", ["Neon", "Argon", "Helium", "Krypton"], 2, "Helium is light and non-flammable."),
        make(389, SEC_SCIENCE, T_CH1, "Across a period from left to right in the modern periodic table, atomic radius generally:", ["Increases", "Decreases", "Stays constant", "First increases then drops"], 1, "Increasing nuclear charge pulls electrons closer."),
        make(390, SEC_SCIENCE, T_CH1, "The electronic configuration 2, 8, 7 belongs to which element?", ["Oxygen", "Fluorine", "Chlorine", "Sulphur"], 2, "Total 17 electrons → Chlorine (Cl)."),
        make(391, SEC_SCIENCE, T_CH1, "Which subatomic particle carries a negative charge and negligible mass?", ["Proton", "Neutron", "Electron", "Positron"], 2, "Electron."),
        make(392, SEC_SCIENCE, T_CH1, "Which phenomenon explains why ice floats on liquid water?", ["Low boiling point", "Hydrogen bonding creating open crystal lattice", "Ionic repulsion", "High density of ice"], 1, "Open hexagonal H-bonded lattice makes ice less dense than water."),

        # Chemistry 2 (393-412)
        make(393, SEC_SCIENCE, T_CH2, "What is the pH of a neutral aqueous solution at 25°C?", ["0", "5", "7", "14"], 2, "pH 7."),
        make(394, SEC_SCIENCE, T_CH2, "Which acid is present in the human stomach to aid protein digestion?", ["Nitric acid", "Hydrochloric acid", "Acetic acid", "Sulphuric acid"], 1, "Hydrochloric acid (HCl)."),
        make(395, SEC_SCIENCE, T_CH2, "Which gas is released when dilute hydrochloric acid reacts with zinc granules?", ["Oxygen", "Nitrogen", "Hydrogen", "Carbon dioxide"], 2, "Zn + 2HCl → ZnCl₂ + H₂↑."),
        make(396, SEC_SCIENCE, T_CH2, "Rusting of iron is an example of:", ["Reduction", "Oxidation (corrosion)", "Neutralization", "Sublimation"], 1, "Oxidation of iron to hydrated iron(III) oxide."),
        make(397, SEC_SCIENCE, T_CH2, "What is the chemical formula of Baking Soda?", ["Na₂CO₃", "NaHCO₃", "CaCO₃", "CaOCl₂"], 1, "Sodium bicarbonate (NaHCO₃)."),
        make(398, SEC_SCIENCE, T_CH2, "Brass is an alloy primarily composed of:", ["Copper and Tin", "Copper and Zinc", "Iron and Chromium", "Aluminium and Magnesium"], 1, "Brass = Cu + Zn (Bronze = Cu + Sn)."),
        make(399, SEC_SCIENCE, T_CH2, "Which metal is liquid at standard room temperature?", ["Sodium", "Gallium", "Mercury", "Bismuth"], 2, "Mercury (Hg)."),
        make(400, SEC_SCIENCE, T_CH2, "What is the chemical name of Plaster of Paris?", ["Calcium carbonate", "Calcium sulphate hemihydrate", "Calcium hydroxide", "Calcium chloride"], 1, "CaSO₄·½H₂O."),
        make(401, SEC_SCIENCE, T_CH2, "Which process prevents iron sheets from rusting by coating with zinc?", ["Anodizing", "Galvanization", "Saponification", "Calcination"], 1, "Galvanization."),
        make(402, SEC_SCIENCE, T_CH2, "In an endothermic reaction, heat is:", ["Released to surroundings", "Absorbed from surroundings", "Neither absorbed nor released", "Converted into mass only"], 1, "Heat is absorbed."),
        make(403, SEC_SCIENCE, T_CH2, "Which allotrope of carbon is a good conductor of electricity?", ["Diamond", "Graphite", "Fullerene insulator", "None"], 1, "Graphite has delocalized π-electrons."),
        make(404, SEC_SCIENCE, T_CH2, "What is 'Dry Ice'?", ["Frozen nitrogen", "Solid carbon dioxide", "Supercooled water", "Frozen ammonia"], 1, "Solid CO₂."),
        make(405, SEC_SCIENCE, T_CH2, "Temporary hardness of water is caused by dissolved:", ["Bicarbonates of Ca and Mg", "Chlorides of Na and K", "Sulphates of Fe", "Nitrates of K"], 0, "Ca(HCO₃)₂ and Mg(HCO₃)₂."),
        make(406, SEC_SCIENCE, T_CH2, "Which gas gives a pungent smell and turns moist red litmus paper blue?", ["SO₂", "NH₃", "CO₂", "H₂S"], 1, "Ammonia (NH₃) is basic."),
        make(407, SEC_SCIENCE, T_CH2, "What is the primary constituent of biogas and natural gas?", ["Ethane", "Propane", "Methane", "Butane"], 2, "Methane (CH₄)."),
        make(408, SEC_SCIENCE, T_CH2, "Which functional group defines alcohols?", ["−COOH", "−CHO", "−OH", "−CO−"], 2, "Hydroxyl group (−OH)."),
        make(409, SEC_SCIENCE, T_CH2, "Which chemical is added to LPG cylinders to detect leakage by smell?", ["Chloroform", "Ethyl mercaptan", "Methanol", "Acetone"], 1, "Ethyl mercaptan (ethanethiol)."),
        make(410, SEC_SCIENCE, T_CH2, "In a redox reaction, the substance that loses electrons undergoes:", ["Reduction", "Oxidation", "Neutralization", "Precipitation"], 1, "OIL RIG: Oxidation Is Loss of electrons."),
        make(411, SEC_SCIENCE, T_CH2, "Aqua regia is a freshly prepared 3:1 mixture of concentrated:", ["HCl and HNO₃", "H₂SO₄ and HCl", "HNO₃ and H₂SO₄", "HF and HCl"], 0, "3 parts HCl : 1 part HNO₃."),
        make(412, SEC_SCIENCE, T_CH2, "Which metal exhibits the highest electrical conductivity?", ["Copper", "Gold", "Silver", "Aluminium"], 2, "Silver (Ag)."),

        # Biology 1 (413-432)
        make(413, SEC_SCIENCE, T_BIO1, "Which cell organelle is called the 'powerhouse of the cell'?", ["Ribosome", "Golgi apparatus", "Mitochondria", "Lysosome"], 2, "Mitochondria generate ATP."),
        make(414, SEC_SCIENCE, T_BIO1, "Which organelle is responsible for protein synthesis?", ["Lysosome", "Ribosome", "Vacuole", "Centrosome"], 1, "Ribosomes."),
        make(415, SEC_SCIENCE, T_BIO1, "Which blood group is universally known as the 'Universal Donor'?", ["AB+", "AB−", "O−", "O+"], 2, "O negative lacks A, B, and Rh antigens."),
        make(416, SEC_SCIENCE, T_BIO1, "Which blood vessels carry oxygenated blood from the lungs to the left atrium of the heart?", ["Pulmonary arteries", "Pulmonary veins", "Vena cava", "Aorta"], 1, "Pulmonary veins."),
        make(417, SEC_SCIENCE, T_BIO1, "Deficiency of Vitamin C causes which disease?", ["Rickets", "Scurvy", "Beriberi", "Pellagra"], 1, "Scurvy."),
        make(418, SEC_SCIENCE, T_BIO1, "Deficiency of Vitamin D causes which condition in children?", ["Night blindness", "Rickets", "Anaemia", "Goitre"], 1, "Rickets."),
        make(419, SEC_SCIENCE, T_BIO1, "Which hormone regulates blood sugar levels by lowering glucose?", ["Adrenaline", "Insulin", "Thyroxine", "Glucagon"], 1, "Insulin."),
        make(420, SEC_SCIENCE, T_BIO1, "Which mineral deficiency leads to Goitre (enlarged thyroid)?", ["Iron", "Iodine", "Calcium", "Potassium"], 1, "Iodine."),
        make(421, SEC_SCIENCE, T_BIO1, "Which part of the human brain maintains balance and posture?", ["Cerebrum", "Cerebellum", "Medulla oblongata", "Thalamus"], 1, "Cerebellum."),
        make(422, SEC_SCIENCE, T_BIO1, "Which vitamin is essential for normal blood clotting?", ["Vitamin A", "Vitamin B12", "Vitamin K", "Vitamin E"], 2, "Vitamin K."),
        make(423, SEC_SCIENCE, T_BIO1, "The functional filtration unit of the human kidney is the:", ["Neuron", "Nephron", "Alveolus", "Villus"], 1, "Nephron."),
        make(424, SEC_SCIENCE, T_BIO1, "Where does the majority of nutrient absorption occur in the human digestive tract?", ["Stomach", "Small intestine", "Large intestine", "Oesophagus"], 1, "Small intestine (villi)."),
        make(425, SEC_SCIENCE, T_BIO1, "Which pigment gives human blood its red colour and transports oxygen?", ["Melanin", "Haemoglobin", "Chlorophyll", "Bilirubin"], 1, "Haemoglobin."),
        make(426, SEC_SCIENCE, T_BIO1, "Which disease is caused by the bacterium Mycobacterium tuberculosis?", ["Cholera", "Tuberculosis", "Malaria", "Dengue"], 1, "Tuberculosis (TB)."),
        make(427, SEC_SCIENCE, T_BIO1, "Malaria is transmitted to humans through the bite of which vector?", ["Male Anopheles", "Female Anopheles mosquito", "Aedes mosquito", "Culex mosquito"], 1, "Female Anopheles mosquito."),
        make(428, SEC_SCIENCE, T_BIO1, "Which component of blood is primarily responsible for clotting?", ["RBCs", "WBCs", "Platelets", "Plasma albumin"], 2, "Platelets (thrombocytes)."),
        make(429, SEC_SCIENCE, T_BIO1, "What is the normal resting pH range of human arterial blood?", ["6.8 – 7.0", "7.35 – 7.45", "7.8 – 8.0", "6.0 – 6.5"], 1, "7.35–7.45."),
        make(430, SEC_SCIENCE, T_BIO1, "Which enzyme in human saliva initiates starch digestion?", ["Pepsin", "Trypsin", "Salivary amylase", "Lipase"], 2, "Salivary amylase (ptyalin)."),
        make(431, SEC_SCIENCE, T_BIO1, "Which tissue transports water and dissolved minerals upward in plants?", ["Phloem", "Xylem", "Cambium", "Cortex"], 1, "Xylem."),
        make(432, SEC_SCIENCE, T_BIO1, "During photosynthesis, oxygen gas is released from the splitting of:", ["Carbon dioxide", "Water", "Glucose", "Chlorophyll"], 1, "Photolysis of water."),

        # Biology 2 (433-450)
        make(433, SEC_SCIENCE, T_BIO2, "Who is known as the Father of Genetics?", ["Charles Darwin", "Gregor Mendel", "Louis Pasteur", "Watson"], 1, "Gregor Mendel."),
        make(434, SEC_SCIENCE, T_BIO2, "How many pairs of chromosomes are present in a normal human somatic cell?", ["22", "23", "44", "46"], 1, "23 pairs (46 chromosomes)."),
        make(435, SEC_SCIENCE, T_BIO2, "Which molecule carries the genetic code in nearly all living organisms?", ["ATP", "DNA", "Starch", "Glycogen"], 1, "DNA."),
        make(436, SEC_SCIENCE, T_BIO2, "In a food chain, the fraction of energy transferred from one trophic level to the next (Lindeman's law) is approximately:", ["1%", "10%", "25%", "50%"], 1, "10% law."),
        make(437, SEC_SCIENCE, T_BIO2, "Which gas is the largest contributor to anthropogenic global warming?", ["Nitrogen", "Carbon dioxide", "Argon", "Neon"], 1, "CO₂."),
        make(438, SEC_SCIENCE, T_BIO2, "What does 'BOD' stand for in water pollution monitoring?", ["Basic Oxygen Demand", "Biochemical Oxygen Demand", "Biological Oxide Density", "Buffered Oxygen Deficit"], 1, "Biochemical Oxygen Demand."),
        make(439, SEC_SCIENCE, T_BIO2, "Acid rain is mainly caused by emissions of:", ["CO and CH₄", "SO₂ and NOₓ", "O₃ and He", "N₂ and Ar"], 1, "Sulphur dioxide and nitrogen oxides."),
        make(440, SEC_SCIENCE, T_BIO2, "Which international protocol targeted the phase-out of ozone-depleting CFCs?", ["Kyoto Protocol", "Montreal Protocol", "Paris Agreement", "Basel Convention"], 1, "Montreal Protocol (1987)."),
        make(441, SEC_SCIENCE, T_BIO2, "Which ecological phenomenon involves progressive toxin concentration up the food chain?", ["Eutrophication", "Biomagnification", "Nitrogen fixation", "Succession"], 1, "Biomagnification."),
        make(442, SEC_SCIENCE, T_BIO2, "Excessive algal blooms in coastal waters caused by fertilizer runoff lead to:", ["Ozonal depletion", "Eutrophication", "Acidification", "Thermal inversion"], 1, "Eutrophication."),
        make(443, SEC_SCIENCE, T_BIO2, "Which organism converts atmospheric nitrogen into usable nitrates in legume root nodules?", ["E. coli", "Rhizobium", "Amoeba", "Penicillium"], 1, "Rhizobium."),
        make(444, SEC_SCIENCE, T_BIO2, "Which of the following is a renewable energy source?", ["Coal", "Tidal energy", "Natural gas", "Uranium ore"], 1, "Tidal energy."),
        make(445, SEC_SCIENCE, T_BIO2, "Which greenhouse gas is released substantially by paddy fields and ruminant livestock?", ["SO₂", "Methane (CH₄)", "CFC-12", "CO"], 1, "Methane (CH₄)."),
        make(446, SEC_SCIENCE, T_BIO2, "Which organ in the human body secretes bile?", ["Pancreas", "Liver", "Stomach", "Spleen"], 1, "Liver secretes bile (stored in gall bladder)."),
        make(447, SEC_SCIENCE, T_BIO2, "In plants, stomatal opening and closing is regulated by:", ["Guard cells", "Root hairs", "Xylem vessels", "Cork cells"], 0, "Guard cells."),
        make(448, SEC_SCIENCE, T_BIO2, "What is the normal systolic/diastolic blood pressure reading of a healthy adult?", ["90/60 mmHg", "120/80 mmHg", "150/100 mmHg", "140/90 mmHg"], 1, "120/80 mmHg."),
        make(449, SEC_SCIENCE, T_BIO2, "Which type of immunity is transferred from mother to infant via colostrum?", ["Active natural", "Passive natural", "Active artificial", "Passive artificial"], 1, "Passive natural immunity (IgA antibodies)."),
        make(450, SEC_SCIENCE, T_BIO2, "What is the primary energy currency of living cells?", ["DNA", "ATP", "RNA", "NADPH"], 1, "ATP (adenosine triphosphate)."),
    ]

    return maths + science
