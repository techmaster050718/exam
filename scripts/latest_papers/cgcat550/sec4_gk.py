"""Section 4: General Knowledge & Current Affairs (Q451-Q550) for CGCAT 550-Q Advanced Practice Paper."""

from .sec1_english import make

SEC_GK = "GK & Current Affairs"


def get_gk():
    T_DEF = "Coast Guard, Defence & Maritime"
    T_CA = "Current Affairs, Space & Awards"
    T_POL = "Indian Polity & Constitution"
    T_HIS = "Indian History & Culture"
    T_GEO = "Geography & Environment"
    T_ECO = "Economy, Orgs & Sports"

    return [
        # Coast Guard, Defence & Maritime (451-470)
        make(451, SEC_GK, T_DEF, "What is the official motto of the Indian Coast Guard?", ["Sham No Varunah", "Vayam Rakshamah", "Nabha Sparsham Deeptam", "Service Before Self"], 1, "Vayam Rakshamah ('We Protect')."),
        make(452, SEC_GK, T_DEF, "Who is the 26th Director General of the Indian Coast Guard?", ["Rakesh Pal", "Paramesh Sivamani", "Virender Singh Pathania", "Krishnaswamy Natarajan"], 1, "Paramesh Sivamani."),
        make(453, SEC_GK, T_DEF, "On which date was the Indian Coast Guard formally established under the Coast Guard Act, 1978?", ["1 February 1977", "18 August 1978", "26 January 1979", "4 December 1978"], 1, "Formal establishment under the Act: 18 August 1978 (interim raising: 1 Feb 1977)."),
        make(454, SEC_GK, T_DEF, "In December 2026, the Indian Coast Guard inducted its second indigenous pollution control vessel built at Goa Shipyard Limited. What is its name?", ["Samudra Prahari", "Samudra Prachet", "Samudra Pratap", "Samudra Rakshak"], 1, "Samudra Prachet (second of the GSL PCV class)."),
        make(455, SEC_GK, T_DEF, "Which Indian Coast Guard vessel built by Goa Shipyard Limited was commissioned in June 2026?", ["ICGS Akshay", "ICGS Vigraha", "ICGS Saksham", "ICGS Sarthak"], 0, "ICGS Akshay (GSL Fast Patrol Vessel)."),
        make(456, SEC_GK, T_DEF, "Where was the 12th National Maritime Search and Rescue Exercise (SAREX-2026) conducted by the Indian Coast Guard in October 2026?", ["Off Kochi", "Off Paradip", "Off Visakhapatnam", "Off Mumbai"], 1, "Off Paradip, Odisha."),
        make(457, SEC_GK, T_DEF, "What is the approximate breadth of India's Exclusive Economic Zone (EEZ) measured from the territorial baseline?", ["12 nautical miles", "24 nautical miles", "200 nautical miles", "350 nautical miles"], 2, "200 nautical miles under UNCLOS."),
        make(458, SEC_GK, T_DEF, "Which international treaty defines territorial sea, contiguous zone, and EEZ limits globally?", ["SOLAS 1974", "UNCLOS 1982", "MARPOL 73/78", "STCW 1978"], 1, "UNCLOS 1982."),
        make(459, SEC_GK, T_DEF, "Where is the headquarters of the Indian Coast Guard located?", ["Mumbai", "Visakhapatnam", "New Delhi", "Kochi"], 2, "New Delhi."),
        make(460, SEC_GK, T_DEF, "Which rank in the Indian Navy is equivalent to 'Deputy Inspector General' in the Indian Coast Guard?", ["Commander", "Captain", "Commodore", "Rear Admiral"], 2, "Commodore (1-star rank)."),
        make(461, SEC_GK, T_DEF, "Which host city conducted the 13th edition of multilateral naval exercise MILAN 2026?", ["Port Blair", "Visakhapatnam", "Kochi", "Karwar"], 1, "Visakhapatnam."),
        make(462, SEC_GK, T_DEF, "Which countries participated alongside India in Malabar 2026 held at Yokosuka, Japan?", ["USA, UK, France", "USA, Japan, Australia", "Japan, South Korea, USA", "Singapore, Australia, Japan"], 1, "Quad nations: India, USA, Japan, Australia."),
        make(463, SEC_GK, T_DEF, "Exercise VARUNA-2026 (24th edition) was conducted between the navies of India and:", ["United Kingdom", "France", "Germany", "Italy"], 1, "India–France bilateral naval exercise."),
        make(464, SEC_GK, T_DEF, "Exercise SLINEX-26 (13th edition) took place in September 2026 between India and:", ["Singapore", "Sri Lanka", "Seychelles", "Saudi Arabia"], 1, "India–Sri Lanka bilateral naval exercise."),
        make(465, SEC_GK, T_DEF, "Where was the maiden BIMSTEC Maritime Security Exercise held in October–November 2026?", ["Visakhapatnam", "Sri Vijaya Puram", "Kochi", "Chennai"], 1, "Sri Vijaya Puram (Andaman & Nicobar)."),
        make(466, SEC_GK, T_DEF, "Which organization operates India's Information Fusion Centre – Indian Ocean Region (IFC-IOR)?", ["DRDO", "Indian Navy", "ISRO", "Ministry of External Affairs"], 1, "Indian Navy (at Gurugram)."),
        make(467, SEC_GK, T_DEF, "Which missile is an indigenous supersonic cruise missile jointly developed by India and Russia?", ["Agni-V", "BrahMos", "Prithvi-II", "Akash"], 1, "BrahMos."),
        make(468, SEC_GK, T_DEF, "Where is the Indian Naval Academy (INA) located?", ["Kochi", "Ezhimala", "Lonavala", "Khadakwasla"], 1, "Ezhimala, Kerala."),
        make(469, SEC_GK, T_DEF, "Which exercise is a bilateral Army Special Forces exercise between India and the USA held in 2026 at Bakloh?", ["Yudh Abhyas", "Vajra Prahar", "Dharma Guardian", "Garuda Shakti"], 1, "Vajra Prahar."),
        make(470, SEC_GK, T_DEF, "Which indigenous air exercise of the Indian Air Force took place in September–October 2026 at Jodhpur with multinational participation?", ["Vayushakti 2026", "Tarang Shakti 2026", "Pitch Black 2026", "Gagan Shakti 2026"], 1, "Tarang Shakti 2026."),

        # Current Affairs, Space & Awards (471-485)
        make(471, SEC_GK, T_CA, "Which country hosted the 18th BRICS Summit in September 2026 at Bharat Mandapam, New Delhi?", ["Brazil", "India", "Russia", "China"], 1, "India."),
        make(472, SEC_GK, T_CA, "What was the official theme/motto of India's 2026 BRICS Chairship?", ["Strengthening Multilateralism", "Building for Resilience, Innovation, Cooperation and Sustainability", "One Earth, One Family", "Global South Unity"], 1, "Building for Resilience, Innovation, Cooperation and Sustainability."),
        make(473, SEC_GK, T_CA, "Who won the 2026 Nobel Prize in Physics for decisive contributions to the IceCube Neutrino Observatory?", ["John Clarke", "Francis Halzen", "Anne Carson", "Georg Nagel"], 1, "Francis Halzen."),
        make(474, SEC_GK, T_CA, "The 2026 Nobel Prize in Physiology or Medicine was awarded for discoveries concerning light-gated ion channels and:", ["CRISPR editing", "Optogenetics", "mRNA vaccines", "Peripheral immune tolerance"], 1, "Optogenetics."),
        make(475, SEC_GK, T_CA, "Who was awarded the 2026 Nobel Peace Prize for efforts to promote peace and international law?", ["Navi Pillay", "Maria Corina Machado", "Antonio Guterres", "Volker Turk"], 0, "Navi Pillay."),
        make(476, SEC_GK, T_CA, "Who won the 2026 Nobel Prize in Literature?", ["Han Kang", "Anne Carson", "Jon Fosse", "Margaret Atwood"], 1, "Anne Carson."),
        make(477, SEC_GK, T_CA, "How many Padma Vibhushan awards were approved for 2026 (out of 131 total Padma Awards)?", ["3", "5", "7", "9"], 1, "5 Padma Vibhushan awards."),
        make(478, SEC_GK, T_CA, "Which Indian mission was launched by ISRO on 30 July 2025 using GSLV-F16?", ["EOS-05", "NISAR", "SPADEX", "XPoSat"], 1, "NISAR (NASA–ISRO Synthetic Aperture Radar)."),
        make(479, SEC_GK, T_CA, "Which navigation satellite mission was launched by ISRO on 30 October 2026 aboard GSLV-F18?", ["NVS-01", "NVS-02", "NVS-03", "IRNSS-1I"], 2, "NVS-03."),
        make(480, SEC_GK, T_CA, "Which Indian space docking demonstration mission was launched by PSLV-C60 in December 2024?", ["Proba-3", "SPADEX", "RLV-LEX", "Aditya-L1"], 1, "SPADEX."),
        make(481, SEC_GK, T_CA, "Which country did India defeat in the 2026 Asian Games Men's T20 cricket final in Japan?", ["Afghanistan", "Sri Lanka", "Pakistan", "Bangladesh"], 0, "India defeated Afghanistan.", review=True, reason="Time-sensitive 2026 sports result — verify against official match records."),
        make(482, SEC_GK, T_CA, "Who became the first sportsperson from Mizoram to receive the Arjuna Award in the National Sports Awards 2025 (presented Nov 2026)?", ["Mirabai Chanu", "Lalremsiami Hmar", "Treesa Jolly", "Divya Deshmukh"], 1, "Lalremsiami Hmar (hockey)."),
        make(483, SEC_GK, T_CA, "How many recipients were named for the Major Dhyan Chand Khel Ratna Award in the 2025 National Sports Awards list?", ["Zero (none)", "Two", "Three", "Four"], 0, "Zero (none).", review=True, reason="Time-sensitive 2025/2026 award list — verify against official Ministry of Youth Affairs & Sports notification."),
        make(484, SEC_GK, T_CA, "Which two scientists shared the 2026 Nobel Prize in Chemistry for asymmetric organic synthesis autocatalysis?", ["Kitagawa & Yaghi", "Henri B. Kagan & Kenso Soai", "List & MacMillan", "Bertozzi & Meldal"], 1, "Henri B. Kagan & Kenso Soai."),
        make(485, SEC_GK, T_CA, "Which two economists won the 2026 Nobel Memorial Prize in Economic Sciences?", ["Mokyr & Aghion", "Robert E. Hall & Michael Woodford", "Goldin & Card", "Bernanke & Diamond"], 1, "Robert E. Hall & Michael Woodford."),

        # Indian Polity & Constitution (486-500)
        make(486, SEC_GK, T_POL, "Which Article of the Indian Constitution deals with the Writ Jurisdiction of the Supreme Court?", ["Article 32", "Article 124", "Article 226", "Article 131"], 0, "Article 32 (High Courts: Article 226)."),
        make(487, SEC_GK, T_POL, "Which Constitutional Amendment Act introduced the Goods and Services Tax (GST) in India?", ["99th", "100th", "101st", "102nd"], 2, "101st Amendment Act (2016)."),
        make(488, SEC_GK, T_POL, "The idea of 'Directive Principles of State Policy' (DPSP) in the Indian Constitution was borrowed from:", ["USA", "Ireland", "Canada", "Australia"], 1, "Irish Constitution."),
        make(489, SEC_GK, T_POL, "Which Schedule of the Indian Constitution contains the Anti-Defection Law provisions?", ["8th Schedule", "9th Schedule", "10th Schedule", "11th Schedule"], 2, "10th Schedule (52nd Amendment, 1985)."),
        make(490, SEC_GK, T_POL, "Who presides over a joint sitting of both Houses of the Indian Parliament?", ["President", "Vice-President", "Speaker of Lok Sabha", "Prime Minister"], 2, "Speaker of the Lok Sabha (Article 118)."),
        make(491, SEC_GK, T_POL, "What is the minimum age required to become a member of the Rajya Sabha?", ["21 years", "25 years", "30 years", "35 years"], 2, "30 years."),
        make(492, SEC_GK, T_POL, "Which Article empowers the President of India to promulgate Ordinances when Parliament is not in session?", ["Article 110", "Article 123", "Article 143", "Article 213"], 1, "Article 123 (Governors: Article 213)."),
        make(493, SEC_GK, T_POL, "Money Bills can be introduced exclusively in which House of Parliament?", ["Rajya Sabha", "Lok Sabha", "Either House", "Joint Sitting"], 1, "Lok Sabha only."),
        make(494, SEC_GK, T_POL, "Which Constitutional Amendment lowered the voting age from 21 years to 18 years?", ["42nd", "44th", "61st", "73rd"], 2, "61st Amendment Act (1988/1989)."),
        make(495, SEC_GK, T_POL, "Under which Article is the Finance Commission of India constituted every five years?", ["Article 265", "Article 275", "Article 280", "Article 300A"], 2, "Article 280."),
        make(496, SEC_GK, T_POL, "The Fundamental Duties were added to the Indian Constitution on the recommendation of which committee?", ["Sarkaria Committee", "Swaran Singh Committee", "Punchhi Committee", "Balwant Rai Mehta Committee"], 1, "Swaran Singh Committee (42nd Amendment, 1976)."),
        make(497, SEC_GK, T_POL, "Which writ is issued to a lower court to prevent it from exceeding its jurisdiction?", ["Mandamus", "Prohibition", "Quo Warranto", "Habeas Corpus"], 1, "Prohibition."),
        make(498, SEC_GK, T_POL, "Who appoints the Comptroller and Auditor General (CAG) of India?", ["Prime Minister", "Chief Justice of India", "President of India", "Speaker of Lok Sabha"], 2, "President of India."),
        make(499, SEC_GK, T_POL, "Which Part of the Constitution deals with Emergency Provisions?", ["Part XV", "Part XVI", "Part XVIII", "Part XX"], 2, "Part XVIII (Articles 352–360)."),
        make(500, SEC_GK, T_POL, "The Ninth Schedule was added by which Constitutional Amendment Act?", ["1st Amendment (1951)", "7th Amendment (1956)", "24th Amendment (1971)", "42nd Amendment (1976)"], 0, "1st Amendment Act (1951)."),

        # Indian History & Culture (501-515)
        make(501, SEC_GK, T_HIS, "Who presided over the historic Lahore Session of the Indian National Congress in 1929?", ["Mahatma Gandhi", "Jawaharlal Nehru", "Subhas Chandra Bose", "Sardar Patel"], 1, "Jawaharlal Nehru (Purna Swaraj resolution)."),
        make(502, SEC_GK, T_HIS, "Which battle marked the effective establishment of British political control in Bengal (1757)?", ["Battle of Buxar", "Battle of Plassey", "Battle of Wandiwash", "Third Battle of Panipat"], 1, "Battle of Plassey (1757)."),
        make(503, SEC_GK, T_HIS, "The Doctrine of Lapse was extensively implemented by which Governor-General?", ["Lord Wellesley", "Lord Dalhousie", "Lord Cornwallis", "Lord Ripon"], 1, "Lord Dalhousie."),
        make(504, SEC_GK, T_HIS, "Who founded the 'Brahmo Samaj' in 1828?", ["Swami Vivekananda", "Dayananda Saraswati", "Raja Ram Mohan Roy", "Ishwar Chandra Vidyasagar"], 2, "Raja Ram Mohan Roy."),
        make(505, SEC_GK, T_HIS, "Which Indus Valley site is famous for its ancient tidal dockyard?", ["Harappa", "Mohenjo-daro", "Lothal", "Kalibangan"], 2, "Lothal (Gujarat)."),
        make(506, SEC_GK, T_HIS, "The rock-cut Kailasanatha temple at Ellora was built during the reign of which dynasty?", ["Pallavas", "Rashtrakutas", "Chalukyas", "Cholas"], 1, "Rashtrakutas (Krishna I)."),
        make(507, SEC_GK, T_HIS, "Who wrote the ancient treatise 'Arthashastra'?", ["Kalidasa", "Kautilya (Chanakya)", "Banabhatta", "Panini"], 1, "Kautilya (Chanakya)."),
        make(508, SEC_GK, T_HIS, "In which year was the Quit India Movement launched?", ["1930", "1935", "1940", "1942"], 3, "1942."),
        make(509, SEC_GK, T_HIS, "Which Act introduced dyarchy in the provinces of British India?", ["Indian Councils Act 1909", "Government of India Act 1919", "Government of India Act 1935", "Indian Independence Act 1947"], 1, "Government of India Act 1919 (Montagu–Chelmsford Reforms)."),
        make(510, SEC_GK, T_HIS, "Who was the first Indian to qualify for the Indian Civil Service (ICS)?", ["Dadabhai Naoroji", "Satyendranath Tagore", "Surendranath Banerjee", "Ramesh Chandra Dutt"], 1, "Satyendranath Tagore (1863)."),
        make(511, SEC_GK, T_HIS, "The Third Buddhist Council was convened under the patronage of:", ["Kanishka", "Ashoka", "Ajatashatru", "Kalashoka"], 1, "Emperor Ashoka at Pataliputra."),
        make(512, SEC_GK, T_HIS, "Which medieval ruler built the Grand Trunk Road precursor and introduced the silver 'Rupiya'?", ["Akbar", "Sher Shah Suri", "Alauddin Khalji", "Iltutmish"], 1, "Sher Shah Suri."),
        make(513, SEC_GK, T_HIS, "Who was the founder of the 'Forward Bloc' in 1939?", ["Bhagat Singh", "Subhas Chandra Bose", "C. R. Das", "Lala Lajpat Rai"], 1, "Subhas Chandra Bose."),
        make(514, SEC_GK, T_HIS, "The Khilafat Movement in India was closely aligned with which Gandhian movement?", ["Champaran Satyagraha", "Non-Cooperation Movement", "Civil Disobedience Movement", "Quit India Movement"], 1, "Non-Cooperation Movement (1920)."),
        make(515, SEC_GK, T_HIS, "Which Gupta ruler is often referred to as the 'Napoleon of India' by historians?", ["Chandragupta I", "Samudragupta", "Skandagupta", "Chandragupta II"], 1, "Samudragupta."),

        # Geography & Environment (516-530)
        make(516, SEC_GK, T_GEO, "Which channel separates the Andaman Islands from the Nicobar Islands?", ["Eight Degree Channel", "Nine Degree Channel", "Ten Degree Channel", "Duncan Passage"], 2, "Ten Degree Channel."),
        make(517, SEC_GK, T_GEO, "Which Indian state has the longest coastline?", ["Andhra Pradesh", "Tamil Nadu", "Gujarat", "Maharashtra"], 2, "Gujarat."),
        make(518, SEC_GK, T_GEO, "The 'Zoji La' pass connects Srinagar with:", ["Jammu", "Leh", "Kargil only", "Manali"], 1, "Srinagar and Leh (Ladakh)."),
        make(519, SEC_GK, T_GEO, "Which river is known as the 'Sorrow of Bihar' due to frequent shifting of its course?", ["Damodar", "Kosi", "Gandak", "Son"], 1, "Kosi."),
        make(520, SEC_GK, T_GEO, "Which ocean current is a cold current?", ["Gulf Stream", "Kuroshio Current", "Benguela Current", "Agulhas Current"], 2, "Benguela Current (west coast of southern Africa)."),
        make(521, SEC_GK, T_GEO, "The Tropic of Cancer passes through how many Indian states?", ["6", "7", "8", "9"], 2, "8 states."),
        make(522, SEC_GK, T_GEO, "Where is the headquarters of the International Maritime Organization (IMO)?", ["Geneva", "London", "Paris", "New York"], 1, "London, UK."),
        make(523, SEC_GK, T_GEO, "Which strait connects the Persian Gulf with the Gulf of Oman?", ["Strait of Malacca", "Strait of Hormuz", "Bab-el-Mandeb", "Bosphorus Strait"], 1, "Strait of Hormuz."),
        make(524, SEC_GK, T_GEO, "Which type of soil is best suited for cotton cultivation in India?", ["Alluvial soil", "Black (Regur) soil", "Laterite soil", "Red soil"], 1, "Black (Regur) soil."),
        make(525, SEC_GK, T_GEO, "The Great Barrier Reef is situated off the northeastern coast of:", ["New Zealand", "Australia", "Indonesia", "Philippines"], 1, "Australia."),
        make(526, SEC_GK, T_GEO, "Which Indian biosphere reserve is located in Meghalaya?", ["Nokrek", "Manas", "Nanda Devi", "Simlipal"], 0, "Nokrek Biosphere Reserve."),
        make(527, SEC_GK, T_GEO, "Which layer of the atmosphere contains the ozone layer that absorbs most UV radiation?", ["Troposphere", "Stratosphere", "Mesosphere", "Thermosphere"], 1, "Stratosphere."),
        make(528, SEC_GK, T_GEO, "Which city is known as the 'Gateway of India' and hosts Western Naval Command HQ?", ["Kochi", "Mumbai", "Mangalore", "Panaji"], 1, "Mumbai."),
        make(529, SEC_GK, T_GEO, "What is the highest peak in the Western Ghats (Anamalai Hills)?", ["Doddabetta", "Anamudi", "Mahendragiri", "Kalsubai"], 1, "Anamudi (2,695 m)."),
        make(530, SEC_GK, T_GEO, "Which river originates near Amarkantak plateau and flows westward into the Arabian Sea?", ["Godavari", "Krishna", "Narmada", "Mahanadi"], 2, "Narmada."),

        # Economy, International Orgs & Sports (531-550)
        make(531, SEC_GK, T_ECO, "Which policy tool is directly used by the RBI to control short-term liquidity by lending to commercial banks?", ["Fiscal Deficit", "Repo Rate", "Direct Tax Rate", "Tariff Quota"], 1, "Repo Rate."),
        make(532, SEC_GK, T_ECO, "What does 'GDP deflator' measure?", ["Exports minus imports", "Ratio of nominal GDP to real GDP (×100)", "Unemployment rate", "Central bank reserves"], 1, "(Nominal GDP / Real GDP) × 100."),
        make(533, SEC_GK, T_ECO, "Where is the headquarters of the New Development Bank (NDB) established by BRICS?", ["New Delhi", "Shanghai", "Moscow", "Johannesburg"], 1, "Shanghai, China."),
        make(534, SEC_GK, T_ECO, "Which international court is seated in The Hague, Netherlands?", ["International Tribunal for the Law of the Sea", "International Court of Justice", "World Trade Organization", "UN Security Council"], 1, "International Court of Justice (ICJ)."),
        make(535, SEC_GK, T_ECO, "Which organization releases the 'World Economic Outlook' report?", ["World Bank", "IMF", "WTO", "UNCTAD"], 1, "International Monetary Fund (IMF)."),
        make(536, SEC_GK, T_ECO, "In economics, 'Stagflation' refers to a simultaneous combination of:", ["High growth and deflation", "High inflation and stagnant growth/high unemployment", "Low inflation and high exports", "Rising wages and zero taxes"], 1, "High inflation + stagnant growth/high unemployment."),
        make(537, SEC_GK, T_ECO, "Which cup/trophy is associated with Indian domestic first-class cricket?", ["Durand Cup", "Ranji Trophy", "Santosh Trophy", "Beighton Cup"], 1, "Ranji Trophy."),
        make(538, SEC_GK, T_ECO, "How many players are on the field per team in a standard Water Polo match?", ["5", "6", "7", "9"], 2, "7 players (6 field + 1 goalkeeper)."),
        make(539, SEC_GK, T_ECO, "Which organization sets global civil aviation standards?", ["IMO", "ICAO", "ITU", "WMO"], 1, "International Civil Aviation Organization (ICAO)."),
        make(540, SEC_GK, T_ECO, "Which Five-Year Plan in India emphasized the 'Mahalanobis Model' of heavy industrialization?", ["First", "Second", "Third", "Fourth"], 1, "Second Five-Year Plan (1956–61)."),
        make(541, SEC_GK, T_ECO, "What is the full form of 'SDR' issued by the International Monetary Fund?", ["Special Deposit Reserve", "Special Drawing Rights", "Sovereign Debt Ratio", "Standard Deficit Rule"], 1, "Special Drawing Rights."),
        make(542, SEC_GK, T_ECO, "Which Indian institution is tasked with overseeing coastal fisheries and ocean observation data from Hyderabad?", ["INCOIS", "DRDL", "NRSC only", "BARC"], 0, "INCOIS (Indian National Centre for Ocean Information Services)."),
        make(543, SEC_GK, T_ECO, "In which city is the headquarters of the International Tribunal for the Law of the Sea (ITLOS) located?", ["Hamburg", "London", "Geneva", "Vienna"], 0, "Hamburg, Germany."),
        make(544, SEC_GK, T_ECO, "The term 'Blue Economy' primarily refers to:", ["Cloud computing industries", "Sustainable use of ocean resources for economic growth", "Aviation deregulation", "Coal-to-liquid fuel conversion"], 1, "Sustainable use of ocean resources for economic growth."),
        make(545, SEC_GK, T_ECO, "Who is regarded as the Father of India's Green Revolution?", ["V. Kurien", "M. S. Swaminathan", "Homi Bhabha", "P. C. Mahalanobis"], 1, "M. S. Swaminathan."),
        make(546, SEC_GK, T_ECO, "Which financial index tracks the performance of the top 30 companies listed on the Bombay Stock Exchange?", ["Nifty 50", "SENSEX", "Nifty Next 50", "BSE Midcap"], 1, "BSE SENSEX."),
        make(547, SEC_GK, T_ECO, "Which body recommends the distribution of net tax proceeds between the Union and the States in India?", ["NITI Aayog", "GST Council", "Finance Commission", "RBI"], 2, "Finance Commission."),
        make(548, SEC_GK, T_ECO, "What is the term 'FDI' in international economics?", ["Federal Deposit Index", "Foreign Direct Investment", "Fiscal Deficit Indicator", "Fixed Domestic Income"], 1, "Foreign Direct Investment."),
        make(549, SEC_GK, T_ECO, "Where are the headquarters of the World Health Organization (WHO)?", ["Paris", "Rome", "Geneva", "Vienna"], 2, "Geneva, Switzerland."),
        make(550, SEC_GK, T_ECO, "The 'Dhyan Chand' Trophy is traditionally associated with which sport?", ["Cricket", "Hockey", "Badminton", "Football"], 1, "Hockey."),
    ]
