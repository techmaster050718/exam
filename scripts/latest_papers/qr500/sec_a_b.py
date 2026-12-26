"""Sections A (Profit and Loss, Q1-Q55) and B (Seating Arrangement & Puzzles, Q56-Q155)."""

SECTION_A = "Profit and Loss"
SECTION_B = "Seating Arrangement & Puzzles"


def q(num, sec, diff, text, opts, ans, exp="", passage=None, passage_title=None, source="[Orig.]", review=False, reason=None):
    return {
        "num": num,
        "section": sec,
        "difficulty": diff,
        "q": text,
        "options": opts,
        "answer": ans,
        "explanation": exp,
        "passage": passage,
        "passageTitle": passage_title,
        "sourceTag": source,
        "reviewRequired": review,
        "reviewReason": reason,
    }


def get_section_a():
    qs = [
        q(1, SECTION_A, "EASY", "An article bought for Rs. 800 is sold for Rs. 920. What is the profit percentage?",
          ["12%", "14%", "15%", "16%"], 2, "Profit = 920 − 800 = 120; Profit% = (120/800) × 100 = 15%."),
        q(2, SECTION_A, "EASY", "A watch purchased at Rs. 1,250 is sold for Rs. 1,100. Find the loss percentage.",
          ["10%", "12%", "13.6%", "15%"], 1, "Loss = 1250 − 1100 = 150; Loss% = (150/1250) × 100 = 12%."),
        q(3, SECTION_A, "EASY", "By selling a chair for Rs. 1,380, a carpenter gains 15%. What was its cost price?",
          ["Rs. 1,150", "Rs. 1,180", "Rs. 1,200", "Rs. 1,220"], 2, "CP = 1380 / 1.15 = Rs. 1,200."),
        q(4, SECTION_A, "EASY", "A bicycle costs Rs. 2,400. If it is sold at a loss of 16%, what is the selling price?",
          ["Rs. 1,984", "Rs. 2,016", "Rs. 2,040", "Rs. 2,084"], 1, "SP = 2400 × 0.84 = Rs. 2,016."),
        q(5, SECTION_A, "EASY", "The marked price of a jacket is Rs. 1,500. A shopkeeper offers an 18% discount. What is the selling price?",
          ["Rs. 1,200", "Rs. 1,220", "Rs. 1,230", "Rs. 1,270"], 2, "SP = 1500 × 0.82 = Rs. 1,230."),
        q(6, SECTION_A, "EASY", "A book marked at Rs. 900 is sold for Rs. 765. What percentage discount is offered?",
          ["12%", "13.5%", "15%", "18%"], 2, "Discount = 900 − 765 = 135; Discount% = (135/900) × 100 = 15%."),
        q(7, SECTION_A, "EASY", "Selling an item for Rs. 630 incurs a 10% loss. At what price should it be sold to earn a 20% profit?",
          ["Rs. 780", "Rs. 800", "Rs. 820", "Rs. 840"], 3, "CP = 630 / 0.9 = 700; new SP = 700 × 1.2 = Rs. 840."),
        q(8, SECTION_A, "EASY", "Two successive discounts of 20% and 10% are equivalent to a single discount of:",
          ["26%", "28%", "29%", "30%"], 1, "Equivalent discount = 20 + 10 − (20×10)/100 = 28%."),
        q(9, SECTION_A, "EASY", "If the cost price of 20 pens equals the selling price of 16 pens, find the profit percentage.",
          ["20%", "22.5%", "25%", "30%"], 2, "Profit% = ((20 − 16)/16) × 100 = 25%."),
        q(10, SECTION_A, "EASY", "Two articles are bought at Rs. 500 each. One is sold at a 20% profit and the other at a 10% loss. What is the overall profit percentage?",
          ["4%", "5%", "6%", "10%"], 1, "Total CP = 1000; profit = 100 − 50 = 50; overall profit% = 5%."),
        q(11, SECTION_A, "EASY", "A trader sells two lamps for Rs. 1,200 each, gaining 20% on one and losing 20% on the other. What is the net result?",
          ["No profit, no loss", "2% loss", "4% loss", "4% profit"], 2, "Equal SP with +x% and −x% gives net loss = x²/100% = 400/100 = 4% loss."),
        q(12, SECTION_A, "EASY", "A dealer marks goods 25% above cost price and allows a 20% discount. What is his profit or loss percentage?",
          ["5% profit", "No profit, no loss", "5% loss", "2% loss"], 1, "SP = 1.25 × 0.80 × CP = 1.00 CP, so no profit, no loss."),
        q(13, SECTION_A, "EASY", "A grocer claims to sell rice at cost price but uses an 800 g weight instead of 1 kg. Find his profit percentage.",
          ["20%", "22%", "25%", "30%"], 2, "Profit% = ((1000 − 800)/800) × 100 = 25%."),
        q(14, SECTION_A, "EASY", "If the ratio of the cost price to the selling price of an article is 5: 6, what is the profit percentage?",
          ["16.67%", "18%", "20%", "25%"], 2, "Profit% = ((6 − 5)/5) × 100 = 20%."),
        q(15, SECTION_A, "EASY", "A man buys a second-hand scooter for Rs. 4,500 and spends Rs. 500 on repairs. If he sells it for Rs. 5,750, what is his gain percentage?",
          ["12.5%", "15%", "16%", "18%"], 1, "Total CP = 4500 + 500 = 5000; gain = 750; gain% = (750/5000) × 100 = 15%."),
        q(16, SECTION_A, "EASY", "After allowing a discount of 20%, a saree is sold for Rs. 1,120. What was its marked price?",
          ["Rs. 1,344", "Rs. 1,380", "Rs. 1,400", "Rs. 1,450"], 2, "MP = 1120 / 0.80 = Rs. 1,400."),
        q(17, SECTION_A, "MEDIUM", "A merchant marks his goods 40% above cost price and allows a discount of 15%. What is his net profit percentage?",
          ["15%", "19%", "21%", "25%"], 1, "SP = 1.40 × 0.85 × CP = 1.19 CP → 19% profit."),
        q(18, SECTION_A, "MEDIUM", "A shopkeeper gives a 20% discount on the marked price and still makes a 20% profit. By what percentage above CP did he mark the item?",
          ["40%", "45%", "50%", "60%"], 2, "MP/CP = 120/80 = 1.5 → 50% above CP."),
        q(19, SECTION_A, "MEDIUM", "Find the single equivalent discount for three successive discounts of 10%, 20%, and 25%.",
          ["44%", "45%", "46%", "48%"], 2, "Net factor = 0.9 × 0.8 × 0.75 = 0.54 → discount = 46%."),
        q(20, SECTION_A, "MEDIUM", "If an article is sold at a 12% profit instead of an 8% loss, the seller gets Rs. 300 more. Find the cost price.",
          ["Rs. 1,200", "Rs. 1,400", "Rs. 1,500", "Rs. 1,600"], 2, "20% of CP = 300 → CP = Rs. 1,500."),
        q(21, SECTION_A, "MEDIUM", "A shopkeeper sells goods at a 10% profit and also uses a 900 g weight instead of 1 kg. What is his actual profit percentage?",
          ["20%", "21.11%", "22.22%", "25%"], 2, "Factor = 1.10 × (1000/900) = 11/9 = 1.2222 → 22.22% profit."),
        q(22, SECTION_A, "MEDIUM", "A trader claims to sell sugar at a 10% loss, but actually uses an 800 g weight for 1 kg. Find his true profit percentage.",
          ["10%", "12.5%", "15%", "18%"], 1, "Factor = 0.90 × (1000/800) = 1.125 → 12.5% profit."),
        q(23, SECTION_A, "MEDIUM", "Under a festival scheme 'Buy 5, Get 2 Free', what is the effective discount percentage?",
          ["25%", "28.57%", "33.33%", "40%"], 1, "Discount = 2/(5+2) × 100 = 200/7 ≈ 28.57%."),
        q(24, SECTION_A, "MEDIUM", "A store offers 'Buy 3, Get 1 Free' along with an additional 20% discount on the bill. What is the net discount percentage?",
          ["36%", "38%", "40%", "45%"], 2, "Net factor = (3/4) × 0.80 = 0.60 → 40% discount."),
        q(25, SECTION_A, "MEDIUM", "A trader sells one-third of his stock at 15% profit, one-third at 12% profit, and the remainder at 18% profit. If total profit is Rs. 900, what was the total cost price?",
          ["Rs. 5,400", "Rs. 6,000", "Rs. 6,500", "Rs. 7,200"], 1, "Average profit% = (15+12+18)/3 = 15%; 15% of CP = 900 → CP = Rs. 6,000."),
        q(26, SECTION_A, "MEDIUM", "A merchant sells an article at a 20% profit. Had he bought it at 10% less and sold it for Rs. 66 less, he would have gained 25%. Find the original cost price.",
          ["Rs. 800", "Rs. 840", "Rs. 880", "Rs. 920"], 2, "1.2x − 66 = 1.25(0.9x) = 1.125x ⇒ 0.075x = 66 ⇒ x = Rs. 880."),
        q(27, SECTION_A, "MEDIUM", "If the selling price of an article is doubled, the profit triples. Find the original profit percentage.",
          ["50%", "75%", "100%", "150%"], 2, "2SP − CP = 3(SP − CP) ⇒ SP = 2CP ⇒ 100% profit."),
        q(28, SECTION_A, "MEDIUM", "A vendor buys lemons at 6 for Rs. 5 and sells them at 5 for Rs. 6. What is his profit percentage?",
          ["36%", "40%", "44%", "50%"], 2, "CP = 5/6, SP = 6/5 ⇒ ratio = 36/25 = 1.44 ⇒ 44% profit."),
        q(29, SECTION_A, "MEDIUM", "A sells a painting to B at a 20% profit, and B sells it to C at a 25% profit. If C pays Rs. 1,800, what did A pay for it?",
          ["Rs. 1,100", "Rs. 1,150", "Rs. 1,200", "Rs. 1,250"], 2, "A's CP = 1800 / (1.2 × 1.25) = 1800 / 1.5 = Rs. 1,200."),
        q(30, SECTION_A, "MEDIUM", "The profit earned by selling an item for Rs. 940 equals the loss incurred when sold for Rs. 760. At what price should it be sold to make a 10% profit?",
          ["Rs. 915", "Rs. 925", "Rs. 935", "Rs. 945"], 2, "CP = (940+760)/2 = 850; SP = 850 × 1.1 = Rs. 935."),
        q(31, SECTION_A, "MEDIUM", "Two articles together cost Rs. 2,500. One is sold at a 20% profit and the other at a 20% loss, resulting in the same selling price. Find the cost price of the cheaper article.",
          ["Rs. 900", "Rs. 1,000", "Rs. 1,200", "Rs. 1,250"], 1, "1.2x = 0.8(2500 − x) ⇒ 2x = 2000 ⇒ x = Rs. 1,000."),
        q(32, SECTION_A, "MEDIUM", "A invests Rs. 40,000 for 12 months and B invests Rs. 60,000 for 8 months in a business. If the annual profit is Rs. 24,000, what is B's share?",
          ["Rs. 10,000", "Rs. 12,000", "Rs. 14,000", "Rs. 15,000"], 1, "A:B = (40000×12):(60000×8) = 1:1; B's share = Rs. 12,000."),
        q(33, SECTION_A, "MEDIUM", "A dealer mistakenly calculates his profit percentage on the selling price and reports it as 20%. What is his actual profit percentage on the cost price?",
          ["16.67%", "20%", "24%", "25%"], 3, "If SP = 100, profit = 20, CP = 80; actual profit% = 20/80 = 25%."),
        q(34, SECTION_A, "HARD", "A dishonest trader cheats by 10% while buying (takes 1,100 g for the price of 1 kg) and cheats while selling by giving only 880 g for 1 kg. What is his overall profit percentage?",
          ["20%", "22.5%", "25%", "27.5%"], 2, "Gain factor = 1100/880 = 5/4 = 1.25 ⇒ 25% profit."),
        q(35, SECTION_A, "HARD", "Two articles are sold for Rs. 1,200 each. Overall, the seller makes neither profit nor loss. If one article was sold at a 20% profit, what was the loss percentage on the other?",
          ["12.5%", "14.29%", "16.67%", "20%"], 1, "CP1 = 1200/1.2 = 1000. Total CP = 2400 ⇒ CP2 = 1400. Loss% = 200/1400 = 1/7 ≈ 14.29%."),
        q(36, SECTION_A, "HARD", "An item is marked 50% above its cost price and sold after two successive discounts of 20% and 10%. If the profit earned is Rs. 320, find the marked price.",
          ["Rs. 4,000", "Rs. 5,400", "Rs. 6,000", "Rs. 6,400"], 2, "SP = 1.5 × 0.8 × 0.9 CP = 1.08 CP ⇒ 0.08 CP = 320 ⇒ CP = 4000, MP = 1.5 × 4000 = Rs. 6,000."),
        q(37, SECTION_A, "HARD", "A shopkeeper marks goods 25% above CP, offers a 10% discount, and uses a faulty 900 g weight for 1 kg. What is his actual net profit percentage?",
          ["20%", "22.5%", "25%", "27.5%"], 2, "Factor = 1.25 × 0.90 × (1000/900) = 1.25 ⇒ 25% profit."),
        q(38, SECTION_A, "HARD", "A trader buys goods and sells to B at 25% profit. B sells to C at 20% loss. C sells to D at 15% profit. If D pays Rs. 2,300, how much did the first trader pay?",
          ["Rs. 1,800", "Rs. 1,950", "Rs. 2,000", "Rs. 2,100"], 2, "Factor = 1.25 × 0.80 × 1.15 = 1.15; CP = 2300 / 1.15 = Rs. 2,000."),
        q(39, SECTION_A, "HARD", "A merchant makes a 26% profit after allowing a 10% discount on the marked price. What would be his profit percentage if he increased the discount to 25%?",
          ["2%", "4%", "5%", "8%"], 2, "MP/CP = 126/90 = 1.4. At 25% discount: SP = 1.4 × 0.75 CP = 1.05 CP ⇒ 5% profit."),
        q(40, SECTION_A, "HARD", "A merchant bought two items for a total of Rs. 4,000. He sold the first at an 18% profit and the second at a 12% loss, earning an overall profit of 6%. Find the cost price of the second item.",
          ["Rs. 1,400", "Rs. 1,600", "Rs. 1,800", "Rs. 2,400"], 1, "Alligation: (6−(−12)):(18−6) = 18:12 = 3:2. Second item = (2/5) × 4000 = Rs. 1,600."),
        q(41, SECTION_A, "HARD", "A fruit seller buys 100 mangoes at Rs. 20 each. Twenty mangoes are spoiled in transit. At what price per mango must he sell the remaining ones to earn a 20% overall profit?",
          ["Rs. 26", "Rs. 28", "Rs. 30", "Rs. 32"], 2, "Total CP = 2000; target SP = 2400 across 80 mangoes ⇒ Rs. 30 each."),
        q(42, SECTION_A, "HARD", "An article is sold at a 25% profit. If both the cost price and selling price are increased by Rs. 100, the profit drops to 20%. What was the original cost price?",
          ["Rs. 300", "Rs. 400", "Rs. 500", "Rs. 600"], 1, "(1.25x+100) = 1.2(x+100) ⇒ 0.05x = 20 ⇒ x = Rs. 400."),
        q(43, SECTION_A, "HARD", "A milkman buys pure milk at Rs. 40 per litre, adds water equal to 25% of the milk's volume (at zero cost), and sells the mixture at Rs. 44 per litre. Find his profit percentage.",
          ["32.5%", "35%", "37.5%", "40%"], 2, "1 L costs Rs. 40, gives 1.25 L sold for 1.25 × 44 = Rs. 55. Profit% = 15/40 = 37.5%."),
        q(44, SECTION_A, "HARD", "A and B invest Rs. 50,000 and Rs. 70,000 respectively. A receives 10% of the total profit as a management fee, and the remainder is split in their investment ratio. If total profit is Rs. 60,000, find B's share.",
          ["Rs. 28,500", "Rs. 30,000", "Rs. 31,500", "Rs. 35,000"], 2, "Remaining = 54,000; B's share = (7/12) × 54,000 = Rs. 31,500."),
        q(45, SECTION_A, "HARD", "What is the selling price of Item Q?",
          ["Rs. 3,360", "Rs. 3,402", "Rs. 3,420", "Rs. 3,480"], 1,
          "Item Q: MP = 3000 × 1.40 = 4200; SP = 4200 × 0.9 × 0.9 = Rs. 3,402.",
          passage="CASELET (Q45–Q47): A retailer stocks three items with the following pricing rules: Item P (CP Rs. 2,000; marked up 50%; single discount 20%), Item Q (CP Rs. 3,000; marked up 40%; two successive discounts of 10% each), and Item R (CP Rs. 5,000; marked up 60%; single discount 25%).",
          passage_title="Profit & Loss Caselet (Q45–Q47)"),
        q(46, SECTION_A, "HARD", "Based on the Caselet (Q45–Q47), what is the retailer's combined net profit percentage across all three items (P, Q, and R)?",
          ["16.50%", "17.42%", "18.02%", "19.10%"], 2,
          "SP_P = 2000×1.5×0.8 = 2400; SP_Q = 3402; SP_R = 5000×1.6×0.75 = 6000. Total SP = 11,802 on CP 10,000 ⇒ 18.02% profit.",
          passage="CASELET (Q45–Q47): A retailer stocks three items with the following pricing rules: Item P (CP Rs. 2,000; marked up 50%; single discount 20%), Item Q (CP Rs. 3,000; marked up 40%; two successive discounts of 10% each), and Item R (CP Rs. 5,000; marked up 60%; single discount 25%).",
          passage_title="Profit & Loss Caselet (Q45–Q47)"),
        q(47, SECTION_A, "HARD", "Based on the Caselet (Q45–Q47), if Item Q were offered with a single 20% discount instead of two successive 10% discounts, how would profit on Q change?",
          ["Increases by Rs. 42", "Decreases by Rs. 42", "Remains unchanged", "Decreases by Rs. 84"], 1,
          "MP_Q = 4200. Single 20% discount gives SP = 4200 × 0.8 = 3360 vs 3402 ⇒ profit decreases by Rs. 42.",
          passage="CASELET (Q45–Q47): A retailer stocks three items with the following pricing rules: Item P (CP Rs. 2,000; marked up 50%; single discount 20%), Item Q (CP Rs. 3,000; marked up 40%; two successive discounts of 10% each), and Item R (CP Rs. 5,000; marked up 60%; single discount 25%).",
          passage_title="Profit & Loss Caselet (Q45–Q47)"),
        q(48, SECTION_A, "HARD", "On a coat marked at Rs. 2,500, Store A offers successive discounts of 20% and 10%, while Store B offers a 25% discount plus a flat Rs. 100 coupon. Which store is cheaper and by how much?",
          ["Store A by Rs. 25", "Store B by Rs. 25", "Store B by Rs. 50", "Both cost the same"], 1,
          "Store A = 2500 × 0.8 × 0.9 = Rs. 1,800. Store B = 2500 × 0.75 − 100 = 1875 − 100 = Rs. 1,775. Store B is cheaper by Rs. 25."),
        q(49, SECTION_A, "HARD", "A wholesaler offers 'Buy 12, Get 3 Free' along with a 20% discount on the bill, and still earns a 28% profit. By what percentage above cost price did he mark his goods?",
          ["60%", "80%", "90%", "100%"], 3,
          "Effective SP/MP = (12/15) × 0.8 = 0.64. Since SP = 1.28 CP, MP/CP = 1.28/0.64 = 2.00 ⇒ 100% markup."),
        q(50, SECTION_A, "HARD", "What is the cost price of the sofa?\nStatement I: It was sold for Rs. 18,400 after a 20% discount on the marked price.\nStatement II: If no discount had been offered, the seller would have made a 25% profit.",
          ["Only I is sufficient", "Only II is sufficient", "Both I and II together are needed", "Neither is sufficient"], 2,
          "From I: MP = 18,400/0.8 = 23,000. From II: CP = MP/1.25 = 18,400. Both statements together are required."),
        q(51, SECTION_A, "HARD", "Two merchants A and B each sell an item for Rs. 3,000. A reports a 20% profit calculated on cost price, whereas B reports a 20% profit calculated on selling price. What is the difference between their actual profits?",
          ["Rs. 60", "Rs. 80", "Rs. 100", "Rs. 120"], 2,
          "A's CP = 3000/1.2 = 2500 ⇒ profit = 500. B's profit = 20% of 3000 = 600. Difference = Rs. 100."),
        q(52, SECTION_A, "HARD", "A dealer buys an item, pays Rs. 200 for transport, and sells it at a 20% profit on total cost. Had he bought the item for 20% less (paying the same Rs. 200 transport) and sold it for Rs. 250 less, he would have gained 25%. Find the initial purchase price.",
          ["Rs. 1,100", "Rs. 1,200", "Rs. 1,300", "Rs. 1,400"], 2,
          "1.2(x+200) − 250 = 1.25(0.8x+200) ⇒ 1.2x − 10 = x + 250 ⇒ 0.2x = 260 ⇒ x = Rs. 1,300."),
        q(53, SECTION_A, "HARD", "A trader sells half of his goods at a 20% profit and one-fourth at a 10% loss. At what profit percentage must he sell the remaining one-fourth to earn an overall profit of 12%?",
          ["14%", "16%", "18%", "20%"], 2,
          "0.5(20) + 0.25(−10) + 0.25x = 12 ⇒ 10 − 2.5 + 0.25x = 12 ⇒ 0.25x = 4.5 ⇒ x = 18%."),
        q(54, SECTION_A, "HARD", "A starts a business with Rs. 30,000 and adds Rs. 10,000 after 4 months. B starts with Rs. 40,000 and withdraws Rs. 10,000 after 6 months. Out of a year-end profit of Rs. 8,600, what is A's share?",
          ["Rs. 4,200", "Rs. 4,300", "Rs. 4,400", "Rs. 4,600"], 2,
          "A = 30k×4 + 40k×8 = 440k; B = 40k×6 + 30k×6 = 420k. Ratio 22:21. A's share = (22/43)×8600 = Rs. 4,400."),
        q(55, SECTION_A, "HARD", "A gadget is sold after a 20% discount on its marked price, and 18% GST is then charged on the discounted price. If the final bill is Rs. 2,832 and the shopkeeper's pre-GST profit was 25%, find the cost price.",
          ["Rs. 1,800", "Rs. 1,920", "Rs. 2,000", "Rs. 2,400"], 1,
          "Pre-GST SP = 2832 / 1.18 = 2400. CP = 2400 / 1.25 = Rs. 1,920."),
    ]
    return qs


def get_section_b():
    b1 = "SET B1 (Linear – North): Six friends A, B, C, D, E, F sit in a row facing North. D sits at the extreme left end. E sits at the extreme right end. A sits immediately right of D. B sits immediately left of E. F sits immediately between A and C."
    b2 = "SET B2 (Linear – South): Five persons P, Q, R, S, T sit in a row facing South. P sits exactly in the middle. T is at the westernmost (page-left) end and Q is at the easternmost (page-right) end. R sits immediately to the RIGHT of P (facing South). S sits immediately to the LEFT of P."
    b3 = "SET B3 (Circular – Facing Centre): Six friends P, Q, R, S, T, U sit around a circular table facing the centre. P sits opposite S. Q sits immediately to the RIGHT of P. U sits immediately to the LEFT of P. T sits immediately to the LEFT of U."
    b4 = "SET B4 (Floor – Basic): Five colleagues A, B, C, D, E live on five floors numbered 1 (bottom) to 5 (top). D lives on the ground floor (1). A lives immediately above D. E lives on the top floor (5). C lives immediately below E."
    b5 = "SET B5 (Parallel Rows): Row 1 (A, B, C, D) faces South; Row 2 (P, Q, R, S) faces North. Each person in Row 1 faces one in Row 2. A sits opposite P at the westernmost end. D sits at the easternmost end facing S. Q sits immediately right of P (facing North). B sits immediately left of A (facing South)."
    b6 = "SET B6 (Circular – Facing Outside): Six students K, L, M, N, O, P sit around a circular table facing OUTSIDE (away from centre). K sits opposite N. L sits immediately right of K. M sits immediately right of L. O sits immediately left of K. P sits between O and N."
    b7 = "SET B7 (Square Table – Mixed): Eight executives A, B, C, D, E, F, G, H sit around a square table: four at corners facing the centre, and four at the middle of sides facing outside. A sits at a corner. E sits diagonally opposite A. C sits at the corner to A's immediate left-corner (next clockwise). B sits midway between A and C. D sits midway between C and E. F sits opposite B. H sits between G and A."
    b8 = "SET B8 (Box Stacking): Six boxes P, Q, R, S, T, U are stacked vertically (1=bottom, 6=top). U is at the bottom. T is immediately above U. P is at the top. There are two boxes between P and S. R is placed immediately above S."
    b9 = "SET B9 (Day Scheduling): Six seminars (Maths, Physics, Chemistry, Biology, English, History) are held from Monday to Saturday, one per day. Maths is on Wednesday. Biology is on the last day (Saturday). Physics is immediately after Maths. History is on the first day (Monday). Chemistry is immediately before Biology."
    b10 = "SET B10 (Comparison Height): Six soldiers A, B, C, D, E, F have different heights. F is the tallest and B is the shortest. C is taller than A but shorter than F. D is shorter than A but taller than E. E is taller than B."
    b11 = "SET B11 (Designation Hierarchy): Six employees K, L, M, N, O, P hold distinct ranks from highest to lowest: CEO, VP, GM, Manager, Asst. Manager, Executive. M is the CEO. O is junior to everyone. K is senior to L and immediately junior to M. P is immediately senior to O. N is immediately junior to L."
    b12 = "SET B12 (Circular – Mixed Facing, Alternating): Eight officers A, B, C, D, E, F, G, H sit around a circular table with alternating facing directions (one faces centre, next faces outside). A faces the centre and sits opposite E. Going clockwise from A, the order is A, B, C, D, E, F, G, H."
    b13 = "SET B13 (Floor & Flat): Eight persons P, Q, R, S, T, U, V, W live in a 4-floor building (1=bottom, 4=top), with two flats per floor: Flat A (West) and Flat B (East). P lives on Floor 4, Flat A. Q lives immediately east of P. W lives on Floor 1, Flat B. V lives immediately west of W. R lives in Flat A on Floor 3. U lives immediately above W. T lives in Flat A directly above V. S occupies the remaining flat."
    b14 = "SET B14 (Uncertain Linear – North): An uncertain number of persons sit in a row facing North. A sits 3rd from the left end. Two persons sit between A and B (B to A's right). C sits 3rd to the right of B. Two persons sit between C and D (D to C's right). Exactly one person sits to the right of D."
    b15 = "SET B15 (Hexagonal + Professions): Six professionals sit at the six vertices of a regular hexagon facing the centre: A, B, C, D, E, F. Their professions are Pilot, Doctor, Lawyer, Chef, Nurse, Coach. A (Pilot) sits opposite D (Chef). Going clockwise from A: B (Doctor), C (Lawyer), D (Chef), E (Nurse), F (Coach)."
    b16 = "SET B16 (Rectangular Table): Eight guests A–H sit around a rectangular table facing the centre: three on each long side (North: B, C, D from W to E; South: H, G, F from W to E) and one on each short side (West: A; East: E). (CW order: A, B, C, D, E, F, G, H.)"
    b17 = "SET B17 (Multi-Attribute Linear): Five friends P, Q, R, S, T sit in a row facing North. Each is from a different city and likes a different colour and has a distinct age. P (25, Red) sits at the extreme left end and is from Delhi. T (22, White) sits at the extreme right end and is from Jaipur. R (28, Green) sits in the exact middle and is from Chennai. Q (30, Blue, Mumbai) sits immediately between P and R. S (35, Yellow, Kolkata) occupies the remaining seat."
    b18 = "SET B18 (Month-Date Scheduling): Six workshops A, B, C, D, E, F are scheduled on the 10th and 25th of January, February, and March (Jan 10, Jan 25, Feb 10, Feb 25, Mar 10, Mar 25). A is the first workshop. F is the last. C is in February on a date with 10. B is immediately before C. E is on March 10. D takes the remaining slot."
    b19 = "SET B19 (Year + Blood Relation): Five family members A, B, C, D, E were promoted in five consecutive years: 2018, 2019, 2020, 2021, 2022. A (father of B) was promoted first (2018). C (wife of A) was promoted immediately after A. D (sister of B) was promoted in 2021. E (son of D) was promoted last. B (male) took the remaining year."
    b20 = "SET B20 (Parallel Rows + Colours): Row 1 (A, B, C, facing South) faces Row 2 (P, Q, R, facing North) with left-to-right columns 1, 2, 3. A (Red) sits in column 1 facing P (White). C (Green) sits in column 3 facing R (Yellow). B (Blue) sits in the middle facing Q (Black)."
    b21 = "SET B21 (Box + Weight): Five boxes M, N, O, P, Q are stacked vertically (1=bottom, 5=top) with weights 10, 15, 20, 25, 30 kg. O (30 kg) is in the exact middle (3). Q (25 kg) is at the bottom. M (20 kg) is at the top. P (10 kg) is immediately above Q. N (15 kg) occupies the remaining slot."
    b22 = "SET B22 (Negative Conditions Linear): Six delegates U, V, W, X, Y, Z sit in a row facing North. V sits at the extreme left end and X at the extreme right end. Y sits immediately right of V. Neither U nor Z sits at an end. W is NOT adjacent to V. U sits immediately to the left of W."
    b23 = "SET B23 (Department Floors): Six departments occupy floors 1 (bottom) to 6 (top) in an office tower: HR, IT, Finance, Operations, Legal, Sales. Sales is on the ground floor (1). Legal is on the top floor (6). IT is immediately below Legal. Finance is immediately above HR. Operations is immediately above Sales."

    qs = [
        # B1: D - A - F - C - B - E
        q(56, SECTION_B, "EASY", "Who sits at the 3rd position from the left?", ["A", "F", "C", "B"], 1, "Order (L→R): D, A, F, C, B, E. 3rd from left is F.", b1, "Set B1"),
        q(57, SECTION_B, "EASY", "Who sits immediately right of C?", ["F", "B", "E", "A"], 1, "Order: D, A, F, C, B, E. Immediately right of C is B.", b1, "Set B1"),
        q(58, SECTION_B, "EASY", "How many persons sit between A and E?", ["2", "3", "4", "1"], 1, "Between A (2) and E (6) sit F, C, B (3 persons).", b1, "Set B1"),
        q(59, SECTION_B, "EASY", "Which pair sits at the two extreme ends?", ["A and E", "D and B", "D and E", "D and C"], 2, "D is extreme left, E is extreme right.", b1, "Set B1"),
        # B2 (page L->R): T - R - P - S - Q
        q(60, SECTION_B, "EASY", "Who sits immediately between T and P?", ["Q", "R", "T", "S"], 1, "Facing South, R (right of P) is toward page-left: T, R, P, S, Q. Between T and P is R.", b2, "Set B2"),
        q(61, SECTION_B, "EASY", "Who sits second to the left of R (facing South)?", ["T", "P", "S", "Q"], 2, "Facing South, left is page-right: 1st left of R is P, 2nd left is S.", b2, "Set B2"),
        q(62, SECTION_B, "EASY", "Who sits at the extreme right end of someone facing South?", ["T", "Q", "R", "S"], 0, "Facing South, extreme right is page-left, which is T.", b2, "Set B2"),
        q(63, SECTION_B, "EASY", "How many persons sit between T and S?", ["1", "2", "3", "0"], 1, "Order T, R, P, S, Q ⇒ between T and S are R and P (2 persons).", b2, "Set B2"),
        # B3 (facing centre, CW from P): P, U, T, S, R, Q
        q(64, SECTION_B, "EASY", "Who sits opposite Q?", ["R", "S", "T", "U"], 2, "CW: P, U, T, S, R, Q. Opposite Q is T.", b3, "Set B3"),
        q(65, SECTION_B, "EASY", "Who sits immediately to the right of S?", ["T", "R", "U", "Q"], 0, "Right = CCW. CCW from S is T.", b3, "Set B3"),
        q(66, SECTION_B, "EASY", "Who sits between R and P (going right from P)?", ["Q", "T", "U", "S"], 0, "Right (CCW) from P goes P → Q → R; Q sits between them.", b3, "Set B3"),
        q(67, SECTION_B, "EASY", "Who sits second to the left of T?", ["Q", "R", "S", "None"], 1, "Facing centre, left = CW. Order CW: P, U, T, S, R, Q ⇒ 1st left of T is S, 2nd left is R.", b3, "Set B3"),
        q(68, SECTION_B, "EASY", "Which pair sits immediately adjacent to U?", ["P and S", "P and T", "Q and R", "T and S"], 1, "CW: P, U, T. U sits between P and T.", b3, "Set B3"),
        # B4 (bottom 1 -> top 5): D(1), A(2), B(3), C(4), E(5)
        q(69, SECTION_B, "EASY", "Who lives on the 3rd floor?", ["A", "B", "C", "D"], 1, "Floors: 1-D, 2-A, 3-B, 4-C, 5-E.", b4, "Set B4"),
        q(70, SECTION_B, "EASY", "How many floors are between B and D?", ["0", "1", "2", "3"], 1, "Only Floor 2 (A) is between B (3) and D (1).", b4, "Set B4"),
        q(71, SECTION_B, "EASY", "Who lives immediately above C?", ["B", "A", "E", "D"], 2, "C is on 4, E is on 5.", b4, "Set B4"),
        q(72, SECTION_B, "EASY", "Who lives on the even-numbered floors?", ["A and C", "B and D", "A and E", "C and E"], 0, "Floor 2 = A, Floor 4 = C.", b4, "Set B4"),
        # B5: Row1 (S): A, B, C, D | Row2 (N): P, Q, R, S
        q(73, SECTION_B, "MEDIUM", "Who sits opposite C?", ["P", "Q", "R", "S"], 2, "Row1 (W→E): A B C D; Row2 (W→E): P Q R S. C faces R.", b5, "Set B5"),
        q(74, SECTION_B, "MEDIUM", "Who sits diagonally opposite P?", ["A", "B", "C", "D"], 3, "P is westernmost in Row 2; diagonally opposite is D (easternmost in Row 1).", b5, "Set B5"),
        q(75, SECTION_B, "MEDIUM", "Who sits immediately right of B (facing South)?", ["A", "C", "D", "Q"], 0, "Facing South, right is page-left, which is A.", b5, "Set B5"),
        q(76, SECTION_B, "MEDIUM", "Which pair sits at the easternmost ends?", ["A and P", "D and S", "C and R", "B and Q"], 1, "Easternmost pair is D and S.", b5, "Set B5"),
        # B6 (outside: right=CW): CW from K -> K, L, M, N, P, O
        q(77, SECTION_B, "MEDIUM", "Who sits opposite L?", ["M", "N", "O", "P"], 3, "CW: K, L, M, N, P, O. Opposite L is P.", b6, "Set B6"),
        q(78, SECTION_B, "MEDIUM", "Who sits immediately left of M?", ["L", "N", "K", "O"], 0, "Outside: left = CCW. CCW from M is L.", b6, "Set B6"),
        q(79, SECTION_B, "MEDIUM", "Who sits second to the right of N?", ["O", "P", "K", "L"], 0, "Right = CW: N → P → O.", b6, "Set B6"),
        q(80, SECTION_B, "MEDIUM", "How many persons sit between L and O (either side)?", ["1", "2", "3", "4"], 0, "Shorter arc L–K–O has 1 person (K).", b6, "Set B6"),
        q(81, SECTION_B, "MEDIUM", "Which of the following sits immediately right of P?", ["O", "N", "K", "L"], 0, "Right = CW: P → O.", b6, "Set B6"),
        # B7 Square Table (CW): A(c), B(s), C(c), D(s), E(c), F(s), G(c), H(s)
        q(82, SECTION_B, "MEDIUM", "Which direction is D facing?", ["Centre", "Outside", "North", "Cannot be determined"], 1, "D is midway between C and E (middle of a side), facing Outside.", b7, "Set B7"),
        q(83, SECTION_B, "MEDIUM", "Who sits diagonally opposite C?", ["A", "E", "G", "H"], 2, "Corners CW: A, C, E, G. Opposite C is G.", b7, "Set B7"),
        q(84, SECTION_B, "MEDIUM", "Who sits immediately to the RIGHT of B (facing outside)?", ["A", "C", "D", "H"], 1, "Outside: right = CW. CW from B is C.", b7, "Set B7"),
        q(85, SECTION_B, "MEDIUM", "Who sits midway between E and G?", ["B", "D", "F", "H"], 2, "F is opposite B (which is between A and C), so F is between E and G.", b7, "Set B7"),
        # B8 Box stack (1->6): U, T, S, R, Q, P
        q(86, SECTION_B, "MEDIUM", "Which box sits at position 5 from the bottom?", ["Q", "R", "S", "T"], 0, "Stack 1→6: U(1), T(2), S(3), R(4), Q(5), P(6).", b8, "Set B8"),
        q(87, SECTION_B, "MEDIUM", "How many boxes sit between Q and T?", ["1", "2", "3", "0"], 1, "Between T(2) and Q(5) are S(3) and R(4) — 2 boxes.", b8, "Set B8"),
        q(88, SECTION_B, "MEDIUM", "Which box is immediately below R?", ["Q", "S", "T", "P"], 1, "R is at 4, S is immediately below at 3.", b8, "Set B8"),
        q(89, SECTION_B, "MEDIUM", "Which pair sits at positions 1 and 6?", ["P and U", "Q and T", "R and S", "P and T"], 0, "1 = U, 6 = P.", b8, "Set B8"),
        # B9: Mon=History, Tue=English, Wed=Maths, Thu=Physics, Fri=Chemistry, Sat=Biology
        q(90, SECTION_B, "MEDIUM", "Which seminar is scheduled on Tuesday?", ["Chemistry", "English", "History", "Physics"], 1, "Only Tuesday remains for English.", b9, "Set B9"),
        q(91, SECTION_B, "MEDIUM", "On which day is Chemistry held?", ["Tuesday", "Thursday", "Friday", "Saturday"], 2, "Chemistry is immediately before Biology (Saturday), so Friday.", b9, "Set B9"),
        q(92, SECTION_B, "MEDIUM", "How many seminars occur between History and Physics?", ["1", "2", "3", "4"], 1, "Between Mon (History) and Thu (Physics): Tue and Wed (2 seminars).", b9, "Set B9"),
        q(93, SECTION_B, "MEDIUM", "Which seminar is immediately after Physics?", ["Maths", "Chemistry", "English", "Biology"], 1, "Physics is Thu, Chemistry is Fri.", b9, "Set B9"),
        q(94, SECTION_B, "MEDIUM", "If Maths and English swap days, which seminar is on Wednesday?", ["History", "English", "Physics", "Chemistry"], 1, "English moves to Wednesday.", b9, "Set B9"),
        # B10: F > C > A > D > E > B
        q(95, SECTION_B, "MEDIUM", "Who is the second shortest?", ["A", "D", "E", "C"], 2, "Order: F > C > A > D > E > B. Second shortest is E.", b10, "Set B10"),
        q(96, SECTION_B, "MEDIUM", "How many soldiers are taller than D?", ["2", "3", "4", "1"], 1, "F, C, A are taller than D (3 soldiers).", b10, "Set B10"),
        q(97, SECTION_B, "MEDIUM", "If C is 180 cm and D is 168 cm, what could A's height be?", ["184 cm", "180 cm", "174 cm", "164 cm"], 2, "D < A < C ⇒ 168 < A < 180, so 174 cm.", b10, "Set B10"),
        q(98, SECTION_B, "MEDIUM", "Who is ranked 3rd tallest?", ["A", "C", "D", "E"], 0, "1st F, 2nd C, 3rd A.", b10, "Set B10"),
        # B11: M(CEO) > K(VP) > L(GM) > N(Mgr) > P(Asst) > O(Exec)
        q(99, SECTION_B, "MEDIUM", "Who is the General Manager (GM)?", ["K", "L", "N", "P"], 1, "Order: M(CEO), K(VP), L(GM), N(Manager), P(Asst. Mgr), O(Exec).", b11, "Set B11"),
        q(100, SECTION_B, "MEDIUM", "How many persons are senior to N?", ["1", "2", "3", "4"], 2, "M, K, L are senior to N (3 persons).", b11, "Set B11"),
        q(101, SECTION_B, "MEDIUM", "Who is the Asst. Manager?", ["L", "N", "P", "K"], 2, "P is immediately senior to O (Executive).", b11, "Set B11"),
        q(102, SECTION_B, "MEDIUM", "Which pair includes the Manager and the VP?", ["K and N", "L and P", "M and O", "N and P"], 0, "VP = K, Manager = N.", b11, "Set B11"),
        # B12 CW: A(in), B(out), C(in), D(out), E(in), F(out), G(in), H(out)
        q(103, SECTION_B, "HARD", "Who sits immediately to the RIGHT of B?", ["A", "C", "D", "H"], 1, "B faces outside ⇒ right = CW. CW from B is C.", b12, "Set B12"),
        q(104, SECTION_B, "HARD", "Who sits third to the LEFT of E?", ["B", "C", "G", "H"], 3, "E faces centre ⇒ left = CW. E → F(1) → G(2) → H(3).", b12, "Set B12"),
        q(105, SECTION_B, "HARD", "How many persons face outside between A and E (excluding both)?", ["1", "2", "3", "4"], 1, "On either side between A and E are 2 outside-facing officers (B, D or F, H).", b12, "Set B12"),
        q(106, SECTION_B, "HARD", "Who sits immediately to the LEFT of D?", ["B", "C", "E", "F"], 1, "D faces outside ⇒ left = CCW. CCW from D is C.", b12, "Set B12"),
        q(107, SECTION_B, "HARD", "Which pair faces the SAME direction and sits opposite each other?", ["A and B", "B and F", "A and D", "C and H"], 1, "B and F both face outside and sit opposite each other.", b12, "Set B12"),
        # B13 Floor&Flat: 4(P,Q) 3(R,S) 2(T,U) 1(V,W)
        q(108, SECTION_B, "HARD", "Who lives on Floor 3, Flat B?", ["Q", "R", "S", "U"], 2, "4: P(A), Q(B); 3: R(A), S(B); 2: T(A), U(B); 1: V(A), W(B).", b13, "Set B13"),
        q(109, SECTION_B, "HARD", "Who lives immediately south-west (below & west) of S?", ["R", "T", "U", "V"], 1, "S is (3,B); below & west is (2,A) = T.", b13, "Set B13"),
        q(110, SECTION_B, "HARD", "Which pair lives on the same flat line (vertical column)?", ["P and U", "Q and S", "R and W", "T and Q"], 1, "Q and S are both in Flat B.", b13, "Set B13"),
        q(111, SECTION_B, "HARD", "Who lives immediately below R?", ["P", "S", "T", "V"], 2, "R is (3,A); immediately below is (2,A) = T.", b13, "Set B13"),
        q(112, SECTION_B, "HARD", "How many floors are between Q and W?", ["1", "2", "3", "0"], 1, "Q is on 4, W is on 1 ⇒ 2 floors between them (3 and 2).", b13, "Set B13"),
        # B14: _(1) _(2) A(3) _(4) _(5) B(6) _(7) _(8) C(9) _(10) _(11) D(12) _(13)
        q(113, SECTION_B, "HARD", "What is the total number of persons sitting in the row?", ["11", "12", "13", "14"], 2, "A=3, B=6, C=9, D=12, +1 to D's right = 13.", b14, "Set B14"),
        q(114, SECTION_B, "HARD", "What is B's position from the right end?", ["6th", "7th", "8th", "9th"], 2, "13 − 6 + 1 = 8th from right.", b14, "Set B14"),
        q(115, SECTION_B, "HARD", "How many persons sit between A and C?", ["4", "5", "6", "7"], 1, "Between pos 3 and 9: 9 − 3 − 1 = 5 persons.", b14, "Set B14"),
        q(116, SECTION_B, "HARD", "What is C's position from the left end?", ["8th", "9th", "10th", "11th"], 1, "B=6, C is 3rd right of B ⇒ 9th from left.", b14, "Set B14"),
        q(117, SECTION_B, "HARD", "How many persons sit between B and D?", ["4", "5", "6", "7"], 1, "Between pos 6 and 12: 12 − 6 − 1 = 5 persons.", b14, "Set B14"),
        # B15 CW: A(Pilot), B(Doctor), C(Lawyer), D(Chef), E(Nurse), F(Coach)
        q(118, SECTION_B, "HARD", "Who sits opposite the Doctor?", ["Pilot", "Chef", "Nurse", "Coach"], 2, "Opposite B (Doctor) is E (Nurse).", b15, "Set B15"),
        q(119, SECTION_B, "HARD", "Who sits immediately to the RIGHT of the Lawyer (facing centre)?", ["Doctor", "Chef", "Nurse", "Coach"], 0, "Right = CCW; CCW from C (Lawyer) is B (Doctor).", b15, "Set B15"),
        q(120, SECTION_B, "HARD", "Which profession sits between Nurse and Pilot?", ["Doctor", "Lawyer", "Chef", "Coach"], 3, "CW: E(Nurse), F(Coach), A(Pilot).", b15, "Set B15"),
        q(121, SECTION_B, "HARD", "Who sits second to the LEFT of A?", ["B", "C", "D", "F"], 1, "Left = CW: A → B(1) → C(2).", b15, "Set B15"),
        q(122, SECTION_B, "HARD", "Which pair sits immediately adjacent to the Chef?", ["Lawyer and Nurse", "Doctor and Pilot", "Nurse and Coach", "Pilot and Lawyer"], 0, "Adjacent to D(Chef) are C(Lawyer) and E(Nurse).", b15, "Set B15"),
        # B16 CW: A, B, C, D, E, F, G, H
        q(123, SECTION_B, "HARD", "Who sits directly opposite C?", ["F", "G", "H", "E"], 1, "North middle is C, South middle is G.", b16, "Set B16"),
        q(124, SECTION_B, "HARD", "Who sits immediately to the RIGHT of A (West end, facing centre)?", ["B", "H", "G", "C"], 1, "Right = CCW; CCW from A is H.", b16, "Set B16"),
        q(125, SECTION_B, "HARD", "Who sits immediately to the LEFT of F?", ["E", "G", "D", "H"], 1, "Left = CW; CW from F is G.", b16, "Set B16"),
        q(126, SECTION_B, "HARD", "Who sits opposite the one sitting immediately to the left of B?", ["F", "G", "H", "D"], 1, "Left (CW) of B is C; opposite C is G.", b16, "Set B16"),
        q(127, SECTION_B, "HARD", "How many guests sit between D and H (along the North/West arc)?", ["2", "3", "4", "1"], 1, "North/West arc from D to H: C, B, A (3 guests).", b16, "Set B16"),
        # B17: P(25,Red,Delhi) Q(30,Blue,Mumbai) R(28,Green,Chennai) S(35,Yellow,Kolkata) T(22,White,Jaipur)
        q(128, SECTION_B, "HARD", "What is the age difference between the oldest and youngest friend?", ["10", "12", "13", "15"], 2, "Oldest S(35) − Youngest T(22) = 13.", b17, "Set B17"),
        q(129, SECTION_B, "HARD", "Which colour does the person sitting immediately left of T like?", ["Red", "Blue", "Green", "Yellow"], 3, "Immediately left of T is S, who likes Yellow.", b17, "Set B17"),
        q(130, SECTION_B, "HARD", "Who sits second to the right of the person from Mumbai?", ["P", "R", "S", "T"], 2, "Mumbai = Q(2). 2nd right is S(4).", b17, "Set B17"),
        q(131, SECTION_B, "HARD", "What is the sum of ages of the three middle persons (Q, R, S)?", ["83", "88", "93", "95"], 2, "30 + 28 + 35 = 93.", b17, "Set B17"),
        q(132, SECTION_B, "HARD", "Which person-city-colour combo is CORRECT?", ["Q – Chennai – Blue", "S – Kolkata – Yellow", "R – Delhi – Green", "T – Jaipur – Red"], 1, "S is from Kolkata and likes Yellow.", b17, "Set B17"),
        # B18: Jan10=A, Jan25=B, Feb10=C, Feb25=D, Mar10=E, Mar25=F
        q(133, SECTION_B, "HARD", "On which date is D held?", ["Jan 25", "Feb 10", "Feb 25", "Mar 10"], 2, "Schedule: A(Jan 10), B(Jan 25), C(Feb 10), D(Feb 25), E(Mar 10), F(Mar 25).", b18, "Set B18"),
        q(134, SECTION_B, "HARD", "How many workshops are held between B and E?", ["1", "2", "3", "0"], 1, "Between B(Jan 25) and E(Mar 10): C and D (2 workshops).", b18, "Set B18"),
        q(135, SECTION_B, "HARD", "Which two workshops fall in February?", ["A and B", "C and D", "D and E", "B and C"], 1, "C (Feb 10) and D (Feb 25).", b18, "Set B18"),
        q(136, SECTION_B, "HARD", "Which workshop is immediately after D?", ["C", "E", "F", "B"], 1, "E (Mar 10) follows D (Feb 25).", b18, "Set B18"),
        # B19: 2018=A, 2019=C, 2020=B, 2021=D, 2022=E
        q(137, SECTION_B, "HARD", "In which year was B promoted?", ["2019", "2020", "2021", "2022"], 1, "Remaining year for B is 2020.", b19, "Set B19", "[PYQ-based adaptation: IBPS PO Mains style]"),
        q(138, SECTION_B, "HARD", "How is the person promoted in 2020 related to the person promoted in 2022?", ["Father", "Paternal uncle", "Maternal uncle", "Grandfather"], 2, "B (2020) is brother of D (mother of E, 2022) ⇒ Maternal uncle.", b19, "Set B19", "[PYQ-based adaptation: IBPS PO Mains style]"),
        q(139, SECTION_B, "HARD", "How is the person promoted in 2019 related to E?", ["Mother", "Paternal grandmother", "Maternal grandmother", "Aunt"], 2, "C (2019) is mother of D (mother of E) ⇒ Maternal grandmother.", b19, "Set B19", "[PYQ-based adaptation: IBPS PO Mains style]"),
        q(140, SECTION_B, "HARD", "How many years passed between A's promotion and D's promotion?", ["1", "2", "3", "0"], 2, "2021 − 2018 = 3 years.", b19, "Set B19", "[PYQ-based adaptation: IBPS PO Mains style]"),
        # B20
        q(141, SECTION_B, "HARD", "Who sits opposite the person who likes Blue?", ["P", "Q", "R", "A"], 1, "B likes Blue and faces Q.", b20, "Set B20"),
        q(142, SECTION_B, "HARD", "Which colour does the person diagonally opposite A like?", ["White", "Black", "Yellow", "Green"], 2, "Diagonally opposite A (col 1, Row 1) is R (col 3, Row 2), who likes Yellow.", b20, "Set B20"),
        q(143, SECTION_B, "HARD", "Who sits immediately right of C (facing South)?", ["A", "B", "P", "R"], 1, "Facing South, right is page-left: B sits immediately right of C.", b20, "Set B20"),
        q(144, SECTION_B, "HARD", "Which pair likes Green and Yellow?", ["A and P", "B and Q", "C and R", "C and P"], 2, "C (Green) and R (Yellow).", b20, "Set B20"),
        # B21: 1=Q(25), 2=P(10), 3=O(30), 4=N(15), 5=M(20)
        q(145, SECTION_B, "HARD", "What is the combined weight of the top two boxes (4 and 5)?", ["30 kg", "35 kg", "40 kg", "45 kg"], 1, "N(15) + M(20) = 35 kg.", b21, "Set B21"),
        q(146, SECTION_B, "HARD", "Which box is immediately below the heaviest box?", ["M", "N", "P", "Q"], 2, "Heaviest is O(30) at 3; below it is P(10) at 2.", b21, "Set B21"),
        q(147, SECTION_B, "HARD", "What is the difference in weight between the bottom box and the lightest box?", ["10 kg", "15 kg", "20 kg", "25 kg"], 1, "Bottom Q(25) − lightest P(10) = 15 kg.", b21, "Set B21"),
        q(148, SECTION_B, "HARD", "Which box sits at position 4?", ["M", "N", "O", "P"], 1, "N occupies position 4.", b21, "Set B21"),
        # B22: V(1), Y(2), Z(3), U(4), W(5), X(6)
        q(149, SECTION_B, "HARD", "Who sits at the 3rd position from the left?", ["U", "W", "Y", "Z"], 3, "Order: V, Y, Z, U, W, X. 3rd is Z.", b22, "Set B22"),
        q(150, SECTION_B, "HARD", "How many delegates sit between Y and W?", ["1", "2", "3", "4"], 1, "Between Y(2) and W(5) sit Z and U (2 delegates).", b22, "Set B22"),
        q(151, SECTION_B, "HARD", "Who sits immediately left of X?", ["U", "V", "W", "Z"], 2, "W sits at 5, immediately left of X(6).", b22, "Set B22"),
        q(152, SECTION_B, "HARD", "In Set B22, which pair sits immediately adjacent to U?", ["Y and Z", "Z and W", "W and X", "V and Y"], 1, "Adjacent to U(4) are Z(3) and W(5).", b22, "Set B22"),
        # B23: 1=Sales, 2=Ops, 3=HR, 4=Finance, 5=IT, 6=Legal
        q(153, SECTION_B, "HARD", "Which department is on Floor 4?", ["HR", "IT", "Finance", "Operations"], 2, "Floors: 1-Sales, 2-Ops, 3-HR, 4-Finance, 5-IT, 6-Legal.", b23, "Set B23"),
        q(154, SECTION_B, "HARD", "How many floors separate Legal and Operations?", ["2", "3", "4", "1"], 1, "Between 6 (Legal) and 2 (Ops): floors 3, 4, 5 (3 floors).", b23, "Set B23"),
        q(155, SECTION_B, "HARD", "Which department sits between Operations and Finance?", ["IT", "HR", "Legal", "Sales"], 1, "HR (3) sits between Operations (2) and Finance (4).", b23, "Set B23"),
    ]
    return qs
