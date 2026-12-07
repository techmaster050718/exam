import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "geometry-cds-capf-180.json"

sections = [
    ("Basic Geometrical Foundations", "FOUND", 12),
    ("Parallel Lines and Transversals", "PARA", 12),
    ("Triangles", "TRI", 30),
    ("Quadrilaterals", "QUAD", 18),
    ("Polygons", "POLY", 12),
    ("Circles", "CIRC", 28),
    ("Coordinate Geometry", "COORD", 18),
    ("2D Mensuration", "MENS", 25),
    ("Mixed Advanced Geometry", "MIX", 30),
    ("3D Mensuration", "SOLID", 25),
    ("Advanced Mixed Mensuration", "MIXMEN", 10),
]

questions = []


def add(section, subtopic, difficulty, q, answer, distractors, explanation, source="PRACTICE"):
    step = (len(questions) * 5 + 1) % 4
    ordered = [str(x) for x in distractors]
    ordered.insert(step, str(answer))
    questions.append({
        "id": f"geom-{len(questions) + 1:03d}",
        "type": "MCQ",
        "q": q,
        "options": ordered,
        "answer": step,
        "explanation": explanation,
        "topic": section,
        "subtopic": subtopic,
        "difficulty": difficulty,
        "question_type": "single-correct",
        "source_label": source,
        "sourceType": "PRACTICE",
        "sourceName": "Lakshya original CDS/CAPF geometry bank",
        "sourceReference": "Original synthesis of the CDS and CAPF elementary mathematics syllabus",
        "sourceDescription": "No external PYQ claim; the question is an original competitive-level practice item.",
        "verificationStatus": "VERIFIED_ORIGINAL",
        "examTags": ["CDS", "CAPF AC", "CDS + CAPF AC"],
        "exam": "CDS + CAPF AC",
        "year": None,
        "paper": None,
        "tags": ["GEOMETRY", "CDS", "CAPF AC", "ELEMENTARY MATHEMATICS"],
    })


def gcd(a, b):
    return math.gcd(abs(a), abs(b))


# Basic foundations
S = "Basic Geometrical Foundations"
for i in range(12):
    x = 22 + i * 3
    difference = i + 2
    larger = 45 + difference / 2
    smaller = 90 - larger
    add(S, "Angles and angle pairs",
        "BASIC" if i < 5 else "INTERMEDIATE",
        f"If two complementary angles differ by {difference} degrees, what is the measure of the larger angle?",
        f"{larger:g} degrees",
        [f"{smaller:g} degrees", "45 degrees", f"{90-difference} degrees"],
        f"Let the angles be x and 90 - x. Their difference is {difference}, so x - (90-x) = {difference}. This gives x = {larger:g} degrees for the larger angle.",
        "PRACTICE")

# Parallel lines
S = "Parallel Lines and Transversals"
for i in range(12):
    y = 38 + i * 4
    z = 180 - y
    add(S, "Corresponding and co-interior angles",
        "BASIC" if i < 4 else ("INTERMEDIATE" if i < 9 else "ADVANCED"),
        f"Two parallel lines are cut by a transversal. If a corresponding angle is {y} degrees, which is the measure of its co-interior angle on the same side?",
        z,
        [y, 90 - y if y < 90 else y - 90, y + 10],
        f"For parallel lines, corresponding angles are equal and co-interior angles are supplementary. Thus 180 - {y} = {z} degrees.",
        "PRACTICE")

# Triangles
S = "Triangles"
for i in range(30):
    if i % 5 == 0:
        b = 45 + i
        c = 180 - b - 55
        add(S, "Angle sum property",
            "BASIC" if i < 10 else "INTERMEDIATE",
            f"The angles of a triangle are {55} degrees, {b} degrees and x degrees. Find x.",
            c, [b, 55 + b, 360 - b - 55],
            f"Angle sum = 180 degrees. x = 180 - 55 - {b} = {c} degrees.")
    elif i % 5 == 1:
        a = 3 + i % 7
        b = 4 + i % 5
        c2 = a * a + b * b
        c = math.isqrt(c2)
        if c * c == c2:
            add(S, "Pythagoras theorem",
                "INTERMEDIATE",
                f"A right triangle has perpendicular sides {a} cm and {b} cm. Find the hypotenuse.",
                f"{c} cm", [f"{a + b} cm", f"{abs(a-b)} cm", f"{c + 1} cm"],
                f"By Pythagoras, hypotenuse = sqrt({a}^2 + {b}^2) = sqrt({c2}) = {c} cm.")
        else:
            c = round(math.sqrt(c2), 2)
            add(S, "Pythagoras theorem",
                "INTERMEDIATE",
                f"A right triangle has perpendicular sides {a} cm and {b} cm. Find the hypotenuse to two decimal places.",
                f"{c:.2f} cm", [f"{a + b} cm", f"{abs(a-b)} cm", f"{math.sqrt(a*a+b*b)+1:.2f} cm"],
                f"Hypotenuse = sqrt({a}^2 + {b}^2) = sqrt({c2}) approx {c:.2f} cm.")
    elif i % 5 == 2:
        side = 6 + i
        add(S, "Equilateral triangle",
            "BASIC" if i < 15 else "INTERMEDIATE",
            f"An equilateral triangle has side {side} cm. What is its area?",
            f"{side*side*math.sqrt(3)/4:.2f} sq cm",
            [f"{side*side/2:.2f} sq cm", f"{3*side:.2f} sq cm", f"{side*side:.2f} sq cm"],
            f"The equilateral-triangle area formula is (sqrt(3)/4)a^2 = sqrt(3)/4 x {side}^2 approx {side*side*math.sqrt(3)/4:.2f} sq cm.")
    elif i % 5 == 3:
        short = 5 + i
        hyp = 2 * short
        add(S, "30-60-90 triangle",
            "INTERMEDIATE",
            f"In a 30-60-90 triangle, the shorter leg is {short} cm. Find the hypotenuse.",
            f"{hyp} cm", [f"{short*math.sqrt(3):.2f} cm", f"{short+5} cm", f"{short//2} cm"],
            f"In a 30-60-90 triangle, hypotenuse = 2 times the shorter leg = 2 x {short} = {hyp} cm.",
            "ORIGINAL_ADVANCED")
    else:
        side = 7 + i
        ratio = 2 + i // 5
        add(S, "Similar triangles and area ratios",
            "ADVANCED",
            f"Two triangles are similar and their corresponding sides are in the ratio 1:{ratio}. What is the ratio of their areas?",
            f"1:{ratio*ratio}",
            [f"1:{ratio}", f"{ratio}:1", f"1:{ratio*ratio+1}"],
            f"Areas of similar triangles are in the ratio of the squares of corresponding sides, hence 1:{ratio}^2 = 1:{ratio*ratio}.",
            "ORIGINAL_ADVANCED")

# Quadrilaterals
S = "Quadrilaterals"
for i in range(18):
    if i % 3 == 0:
        l = 8 + i
        w = 5 + i // 3
        add(S, "Rectangle area and perimeter",
            "BASIC" if i < 6 else "INTERMEDIATE",
            f"A rectangle has length {l} cm and breadth {w} cm. Find its perimeter.",
            f"{2*(l+w)} cm",
            [f"{l+w} cm", f"{l*w} cm", f"{2*l+w} cm"],
            f"P = 2(l + b) = 2({l} + {w}) = {2*(l+w)} cm.")
    elif i % 3 == 1:
        a = 70 + i
        add(S, "Parallelogram opposite angles",
            "INTERMEDIATE",
            f"In a parallelogram, one angle is {a} degrees. Find the adjacent angle.",
            f"{180-a} degrees",
            [f"{a} degrees", f"{360-a} degrees", f"{90-a} degrees"],
            f"Adjacent angles in a parallelogram are supplementary. 180 - {a} = {180-a} degrees.")
    else:
        d1 = 10 + i
        d2 = 8 + i // 2
        add(S, "Rhombus area",
            "ADVANCED",
            f"A rhombus has diagonals {d1} cm and {d2} cm. Find its area.",
            f"{d1*d2/2:.1f} sq cm",
            [f"{d1+d2} sq cm", f"{d1*d2} sq cm", f"{d1*d2/4:.1f} sq cm"],
            f"Area of a rhombus = (d1 x d2)/2 = ({d1} x {d2})/2 = {d1*d2/2:.1f} sq cm.",
            "ORIGINAL_ADVANCED")

# Polygons
S = "Polygons"
for i in range(12):
    n = 5 + i
    add(S, "Interior angles and diagonals",
        "INTERMEDIATE" if i < 8 else "ADVANCED",
        f"Find the sum of interior angles of a regular {n}-sided polygon.",
        f"{(n-2)*180} degrees",
        [f"{n*180} degrees", f"{(n+2)*180} degrees", f"{n*90} degrees"],
        f"The sum of interior angles is (n - 2) x 180 = ({n} - 2) x 180 = {(n-2)*180} degrees.")

# Circles
S = "Circles"
for i in range(28):
    r = 4 + i
    if i % 4 == 0:
        add(S, "Circle circumference",
            "BASIC" if i < 12 else "INTERMEDIATE",
            f"Find the circumference of a circle with radius {r} cm (take pi = 22/7).",
            f"{round(2*(22/7)*r, 2):.2f} cm",
            [f"{r*r:.0f} sq cm", f"{round((22/7)*r*r, 2):.2f} sq cm", f"{2*r:.0f} cm"],
            f"C = 2 pi r = 2 x 22/7 x {r} = {round(2*(22/7)*r, 2):.2f} cm.")
    elif i % 4 == 1:
        add(S, "Tangent radius property",
            "INTERMEDIATE",
            f"A tangent is drawn to a circle of radius {r} cm at point P. What is the angle between the radius OP and the tangent?",
            "90 degrees",
            ["45 degrees", "60 degrees", "180 degrees"],
            "The radius to the point of tangency is perpendicular to the tangent, so the angle is 90 degrees.",
            "ORIGINAL_ADVANCED")
    elif i % 4 == 2:
        angle = 36 + i
        add(S, "Angle at the centre",
            "ADVANCED",
            f"The angle subtended by an arc at the centre is {angle} degrees. What angle does the same arc subtend at a point on the remaining circumference?",
            f"{angle//2} degrees",
            [f"{angle} degrees", f"{180-angle} degrees", f"{angle*2} degrees"],
            f"The angle at the centre is twice the angle at the circumference on the same arc. Thus {angle}/2 = {angle//2} degrees.",
            "ORIGINAL_ADVANCED")
    else:
        c = 2 * r
        add(S, "Cyclic quadrilateral",
            "ADVANCED",
            f"In a cyclic quadrilateral, one angle is {c + 20} degrees. Find the opposite angle.",
            f"{160-c} degrees",
            [f"{c+20} degrees", "90 degrees", f"{2*(c+20)} degrees"],
            f"Opposite angles of a cyclic quadrilateral are supplementary: 180 - {c+20} = {160-c} degrees.",
            "ORIGINAL_ADVANCED")

# Coordinate geometry
S = "Coordinate Geometry"
for i in range(18):
    x1 = i - 2
    y1 = i + 1
    x2 = x1 + 3
    y2 = y1 + 4
    dx = x2 - x1
    dy = y2 - y1
    dist2 = dx*dx + dy*dy
    dist = math.isqrt(dist2)
    if i % 3 == 0:
        add(S, "Distance formula",
            "INTERMEDIATE",
            f"Find the distance between ({x1},{y1}) and ({x2},{y2}).",
            f"{dist} units" if dist*dist == dist2 else f"{math.sqrt(dist2):.2f} units",
            [f"{abs(dx)+abs(dy)} units", f"{abs(dx)-abs(dy)} units", f"{dx*dy} units"],
            f"d = sqrt(({x2}-{x1})^2 + ({y2}-{y1})^2) = sqrt({dx}^2 + {dy}^2) = sqrt({dist2}).")
    elif i % 3 == 1:
        mx = (x1+x2)/2
        my = (y1+y2)/2
        add(S, "Midpoint formula",
            "BASIC",
            f"Find the midpoint of ({x1},{y1}) and ({x2},{y2}).",
            f"({mx:g},{my:g})",
            [f"({x1},{y2})", f"({x2},{y1})", f"({mx:g},{y1:g})"],
            f"Midpoint = (({x1}+{x2})/2, ({y1}+{y2})/2) = ({mx:g},{my:g}).")
    else:
        add(S, "Slope and parallel lines",
            "INTERMEDIATE",
            f"A line through ({x1},{y1}) and ({x2},{y2}) has slope:",
            f"{dy/dx:g}",
            [f"{dx/dy:g}", f"{-dy/dx:g}", f"{dx+dy:g}"],
            f"Slope = (y2-y1)/(x2-x1) = {dy}/{dx} = {dy/dx:g}.")

# Mensuration
S = "2D Mensuration"
for i in range(20):
    if i % 4 == 0:
        l = 12 + i
        w = 7 + i // 4
        add(S, "Rectangle composite area",
            "BASIC",
            f"A rectangular field is {l} m by {w} m. Find its area.",
            f"{l*w} sq m",
            [f"{2*(l+w)} sq m", f"{l+w} sq m", f"{l*w+10} sq m"],
            f"Area = length x breadth = {l} x {w} = {l*w} sq m.")
    elif i % 4 == 1:
        b = 8 + i
        h = 5 + i // 2
        add(S, "Triangle area",
            "INTERMEDIATE",
            f"A triangle has base {b} cm and altitude {h} cm. Find its area.",
            f"{b*h/2:.1f} sq cm",
            [f"{b*h} sq cm", f"{b+h} sq cm", f"{(b*h)/4:.1f} sq cm"],
            f"Area = 1/2 x base x height = 1/2 x {b} x {h} = {b*h/2:.1f} sq cm.")
    elif i % 4 == 2:
        a = 6 + i
        b = 10 + i // 2
        h = 4 + i // 4
        add(S, "Trapezium area",
            "ADVANCED",
            f"The parallel sides of a trapezium are {a} cm and {b} cm, and height is {h} cm. Find its area.",
            f"{(a+b)*h/2:.1f} sq cm",
            [f"{(a+b)*h} sq cm", f"{a*b*h/2:.1f} sq cm", f"{(a+b)/h:.1f} sq cm"],
            f"Area = (sum of parallel sides x height)/2 = ({a}+{b})x{h}/2 = {(a+b)*h/2:.1f} sq cm.",
            "ORIGINAL_ADVANCED")
    else:
        r = 7 + i // 4
        add(S, "Semicircle area",
            "INTERMEDIATE",
            f"A semicircle has radius {r} cm. Find its area (take pi = 22/7).",
            f"{round((1/2)*(22/7)*r*r, 2):.2f} sq cm",
            [f"{round((22/7)*r*r, 2):.2f} sq cm", f"{r*2:.0f} cm", f"{r*r:.0f} sq cm"],
            f"Semicircle area = (1/2)pi r^2 = 1/2 x 22/7 x {r}^2 = {round((1/2)*(22/7)*r*r, 2):.2f} sq cm.")

add("2D Mensuration", "Pathways and borders", "ADVANCED",
    "A 60 m by 40 m rectangular lawn has a uniform 2 m wide path running inside along its boundary. Find the area of the path.",
    "384 sq m", ["400 sq m", "416 sq m", "96 sq m"],
    "The inner lawn measures (60-4) m by (40-4) m = 56 m by 36 m. Path area = outer area - inner area = 60x40 - 56x36 = 2400 - 2016 = 384 sq m.",
    "ORIGINAL_ADVANCED")
add("2D Mensuration", "Sector and arc length", "INTERMEDIATE",
    "A sector of a circle has radius 21 cm and central angle 60 degrees. Using pi = 22/7, find its area.",
    "231 sq cm", ["462 sq cm", "154 sq cm", "66 sq cm"],
    "Sector area = (theta/360)pi r^2 = (60/360)x(22/7)x21^2 = 231 sq cm.")
add("Advanced Mixed Mensuration", "Area and perimeter ratio", "ADVANCED",
    "The side of a square is increased by 20%. By what percentage does its area increase?",
    "44%", ["20%", "40%", "48%"],
    "Let the original side be s. The new side is 1.2s, so the new area is (1.2s)^2 = 1.44s^2. The increase is 0.44s^2, or 44%.",
    "ORIGINAL_ADVANCED")
add("2D Mensuration", "Sector arc length", "INTERMEDIATE",
    "A sector of a circle has radius 21 cm and central angle 60 degrees. Using pi = 22/7, find the arc length.",
    "22 cm", ["44 cm", "11 cm", "66 cm"],
    "Arc length = (theta/360)x2pi r = (60/360)x2x(22/7)x21 = 22 cm.")
add("2D Mensuration", "Cost-based area", "INTERMEDIATE",
    "A rectangular floor is 8 m long and 6 m wide. What is the cost of tiling it at Rs 25 per square metre?",
    "Rs 1,200", ["Rs 350", "Rs 1,000", "Rs 2,800"],
    "Floor area = 8x6 = 48 sq m. Cost = 48x25 = Rs 1,200.")

# Mixed advanced
S = "Mixed Advanced Geometry"
for i in range(30):
    kind = i % 6
    if kind == 0:
        side = 8 + i
        add(S, "Triangle and circle",
            "ADVANCED",
            f"A chord is at distance sqrt({side*side-36}) cm from the centre of a circle of radius {side} cm. Find the chord length.",
            f"{12} cm",
            [f"{side} cm", f"{side*2} cm", f"{side+2} cm"],
            "If the distance is d and radius is r, half-chord = sqrt(r^2-d^2). This arrangement gives 6 cm, so the full chord is 12 cm.",
            "ORIGINAL_ADVANCED")
    elif kind == 1:
        n = 6 + i
        add(S, "Polygon and algebra",
            "ADVANCED",
            f"An exterior angle of a regular {n}-sided polygon is:",
            f"{360/n:g} degrees",
            [f"{(n-2)*180/n:g} degrees", f"{180/n:g} degrees", f"{360*(n-2)/n:g} degrees"],
            f"The sum of exterior angles is 360 degrees. Thus each exterior angle = 360/{n} = {360/n:g} degrees.",
            "ORIGINAL_ADVANCED")
    elif kind == 2:
        scale = 1 + i // 6
        tangent = 5 * scale
        radius = 12 * scale
        centre_distance = 13 * scale
        add(S, "Circle tangent and Pythagoras",
            "ADVANCED",
            f"A tangent segment from an external point is {tangent} cm and the point is {centre_distance} cm from the circle centre. Find the radius.",
            f"{radius} cm",
            [f"{tangent} cm", f"{centre_distance} cm", f"{10*scale} cm"],
            f"The radius meets the tangent at 90 degrees. By Pythagoras, r^2 = {centre_distance}^2 - {tangent}^2 = {radius}^2, so r = {radius} cm.",
            "ORIGINAL_ADVANCED")
    elif kind == 3:
        ratio = 2 + i // 6
        add(S, "Similar triangles and area ratio",
            "ADVANCED",
            f"The corresponding sides of two similar triangles are in ratio 1:{ratio}. If the smaller area is 9 sq cm, what is the larger area?",
            f"{9*ratio*ratio} sq cm",
            [f"{9*ratio} sq cm", f"{9+ratio*ratio} sq cm", f"{18*ratio*ratio} sq cm"],
            f"Area ratio equals the square of the side ratio: 1:{ratio*ratio}. Therefore the larger area is 9 x {ratio*ratio} = {9*ratio*ratio} sq cm.",
            "ORIGINAL_ADVANCED")
    elif kind == 4:
        n = 3 + i % 5
        x = 40 + i
        add(S, "Cyclic quadrilateral and algebra",
            "ADVANCED",
            f"In a cyclic quadrilateral, two opposite angles are {x} degrees and (180-x) degrees. What property verifies that the quadrilateral is cyclic?",
            "Their sum is 180 degrees",
            ["Their difference is 90 degrees", "They are equal", "Their sum is 360 degrees"],
            "A quadrilateral is cyclic when a pair of opposite angles is supplementary.",
            "ORIGINAL_ADVANCED")
    else:
        r = 7 + i // 6
        sector = 60 + i
        add(S, "Sector and composite mensuration",
            "ADVANCED",
            f"The area of a {sector % 180}-degree sector of radius {r} cm is proportional to:",
            f"{(sector % 180)}/360 of the circle",
            ["The diameter", "The chord length", "Twice the circle area"],
            f"Sector area is theta/360 multiplied by pi r^2. With theta = {sector % 180} degrees, the sector fraction is {(sector % 180)}/360.",
            "ORIGINAL_ADVANCED")

# 3D Mensuration
S = "3D Mensuration"
add(S, "Cube: space diagonal", "INTERMEDIATE",
    "A cube has edge 6 cm. What is the length of its space diagonal?",
    "6sqrt(3) cm", ["6sqrt(2) cm", "12sqrt(3) cm", "18 cm"],
    "The space diagonal of a cube is a sqrt(3). With a=6 cm, diagonal = 6sqrt(3) cm.")
add(S, "Cube: surface area and volume", "ADVANCED",
    "The total surface area of a cube is 294 sq cm. Find its volume.",
    "343 cu cm", ["49 cu cm", "686 cu cm", "2,058 cu cm"],
    "6a^2=294 gives a^2=49 and a=7 cm. Volume = a^3 = 7^3 = 343 cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cuboid: space diagonal", "INTERMEDIATE",
    "Find the space diagonal of a cuboid measuring 12 cm by 9 cm by 8 cm.",
    "17 cm", ["15 cm", "19 cm", "29 cm"],
    "Space diagonal = sqrt(l^2+b^2+h^2) = sqrt(12^2+9^2+8^2) = sqrt(289) = 17 cm.")
add(S, "Cuboid: capacity conversion", "ADVANCED",
    "A tank measures 3 m by 2 m by 1.5 m internally. What is its capacity in litres?",
    "9,000 L", ["900 L", "90,000 L", "6,500 L"],
    "Volume = 3x2x1.5 = 9 m^3. Since 1 m^3 = 1,000 L, capacity = 9,000 L.",
    "ORIGINAL_ADVANCED")
add(S, "Cuboid: lateral surface area", "INTERMEDIATE",
    "A closed cuboid has length 10 cm, breadth 6 cm and height 4 cm. Find its lateral surface area.",
    "128 sq cm", ["248 sq cm", "240 sq cm", "104 sq cm"],
    "LSA = 2h(l+b) = 2x4x(10+6) = 128 sq cm. The top and base are excluded.")
add(S, "Cylinder: volume", "BASIC",
    "A cylinder has radius 3.5 cm and height 20 cm. Using pi = 22/7, find its volume.",
    "770 cu cm", ["1,540 cu cm", "440 cu cm", "245 cu cm"],
    "V = pi r^2h = (22/7)x3.5^2x20 = 770 cu cm.")
add(S, "Cylinder: closed total surface area", "ADVANCED",
    "A closed cylinder has radius 7 cm and height 10 cm. Find its total surface area using pi = 22/7.",
    "748 sq cm", ["440 sq cm", "594 sq cm", "1,540 sq cm"],
    "Closed-cylinder TSA = 2pi r(h+r) = 2x(22/7)x7x(10+7) = 748 sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cylinder: open container surface area", "ADVANCED",
    "An open-top cylindrical container has radius 7 cm and height 10 cm. Find the area of material needed, including its base, using pi = 22/7.",
    "594 sq cm", ["748 sq cm", "440 sq cm", "1,078 sq cm"],
    "An open-top cylinder needs curved area plus one base: 2pi rh + pi r^2 = 440 + 154 = 594 sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Hollow cylinder: material volume", "ADVANCED",
    "A hollow cylindrical pipe is 10 cm long, with external radius 7 cm and internal radius 5 cm. Find the volume of material, using pi = 22/7.",
    "5280/7 cu cm", ["5280 cu cm", "120 cu cm", "240pi cu cm"],
    "Material volume = pi h(R^2-r^2) = (22/7)x10x(49-25) = 5280/7 cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cone: slant height", "BASIC",
    "A right circular cone has radius 7 cm and vertical height 24 cm. Find its slant height.",
    "25 cm", ["31 cm", "17 cm", "sqrt(625) cm"],
    "Slant height l = sqrt(r^2+h^2) = sqrt(7^2+24^2) = sqrt(625) = 25 cm.")
add(S, "Cone: volume", "INTERMEDIATE",
    "Find the volume of a cone with radius 7 cm and height 24 cm, using pi = 22/7.",
    "1,232 cu cm", ["3,696 cu cm", "1,848 cu cm", "616 cu cm"],
    "V = (1/3)pi r^2h = (1/3)x(22/7)x49x24 = 1,232 cu cm.")
add(S, "Cone: curved surface area", "ADVANCED",
    "A cone has radius 7 cm and slant height 25 cm. Find its curved surface area using pi = 22/7.",
    "550 sq cm", ["704 sq cm", "1,100 sq cm", "175 sq cm"],
    "CSA = pi r l = (22/7)x7x25 = 550 sq cm.")
add(S, "Sphere: surface-area scaling", "INTERMEDIATE",
    "If the radius of a sphere is doubled, by what factor does its surface area change?",
    "4", ["2", "6", "8"],
    "Sphere surface area is 4pi r^2. Doubling r multiplies the area by 2^2 = 4.")
add(S, "Sphere: volume scaling", "ADVANCED",
    "The radius of a sphere is increased by 10%. By what percentage does its volume increase?",
    "33.1%", ["10%", "21%", "30%"],
    "Volume scales as r^3. New volume factor = 1.1^3 = 1.331, so the increase is 33.1%.",
    "ORIGINAL_ADVANCED")
add(S, "Hemisphere: total surface area", "INTERMEDIATE",
    "Find the total surface area of a solid hemisphere of radius 7 cm, using pi = 22/7.",
    "462 sq cm", ["308 sq cm", "154 sq cm", "616 sq cm"],
    "Hemisphere TSA includes the circular base: 3pi r^2 = 3x(22/7)x49 = 462 sq cm.")
add(S, "Hemisphere: volume", "ADVANCED",
    "Find the volume of a hemisphere of radius 7 cm, using pi = 22/7.",
    "2156/3 cu cm", ["1,078 cu cm", "686 cu cm", "2156 cu cm"],
    "Hemisphere volume = (2/3)pi r^3 = (2/3)x(22/7)x343 = 2156/3 cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Frustum: volume", "ADVANCED",
    "A frustum has parallel radii 7 cm and 3 cm and vertical height 4 cm. Find its volume in terms of pi.",
    "316pi/3 cu cm", ["124pi/3 cu cm", "316pi cu cm", "79pi/3 cu cm"],
    "V = (pi h/3)(R^2+r^2+Rr) = (4pi/3)(49+9+21) = 316pi/3 cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Frustum: curved surface area", "INTERMEDIATE",
    "A frustum has upper radius 4 cm, lower radius 10 cm and slant height 10 cm. Find its curved surface area in terms of pi.",
    "140pi sq cm", ["100pi sq cm", "280pi sq cm", "60pi sq cm"],
    "Frustum CSA = pi(R+r)s = pi(10+4)10 = 140pi sq cm.")
add(S, "Frustum: total surface area", "ADVANCED",
    "A frustum has radii 10 cm and 4 cm and slant height 10 cm. Find its total surface area in terms of pi.",
    "256pi sq cm", ["140pi sq cm", "216pi sq cm", "296pi sq cm"],
    "TSA = CSA + areas of both circular ends = pi(R+r)s + pi(R^2+r^2) = 140pi + (100+16)pi = 256pi sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Triangular prism: volume", "BASIC",
    "A triangular prism has a triangular cross-section of area 24 sq cm and length 15 cm. Find its volume.",
    "360 cu cm", ["39 cu cm", "180 cu cm", "720 cu cm"],
    "Prism volume = cross-sectional area x length = 24x15 = 360 cu cm.")
add(S, "Triangular prism: total surface area", "ADVANCED",
    "A right triangular prism has a 5-12-13 triangular base and length 10 cm. Find its total surface area.",
    "360 sq cm", ["300 sq cm", "330 sq cm", "390 sq cm"],
    "Base area = (1/2)x5x12 = 30 sq cm. Lateral area = (5+12+13)x10 = 300 sq cm. TSA = 300+2x30 = 360 sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Square pyramid: volume", "INTERMEDIATE",
    "A square pyramid has base side 12 cm and vertical height 8 cm. Find its volume.",
    "384 cu cm", ["1,152 cu cm", "288 cu cm", "576 cu cm"],
    "V = (1/3) x base area x height = (1/3)x12^2x8 = 384 cu cm.")
add(S, "Square pyramid: lateral surface area", "ADVANCED",
    "A square pyramid has base side 12 cm and vertical height 8 cm. Find its lateral surface area.",
    "240 sq cm", ["384 sq cm", "384sqrt(2) sq cm", "480 sq cm"],
    "Face slant height = sqrt(8^2+6^2)=10 cm. LSA = 4x(1/2)x12x10 = 240 sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cube: edge from volume ratio", "ADVANCED",
    "A cube has volume 512 cu cm. What are its edge length and total surface area?",
    "8 cm and 384 sq cm", ["8 cm and 256 sq cm", "16 cm and 1,536 sq cm", "64 cm and 384 sq cm"],
    "Edge = cube root of 512 = 8 cm. TSA = 6a^2 = 6x8^2 = 384 sq cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cylinder: filling time", "ADVANCED",
    "A cylindrical tank of radius 2 m is filled at 0.5 cu m per minute. How long will it take to fill to a depth of 3 m? Give the answer in terms of pi minutes.",
    "24pi min", ["12pi min", "6pi min", "48pi min"],
    "Required volume = pi r^2h = pi x 2^2 x 3 = 12pi cu m. Time = volume/rate = 12pi/0.5 = 24pi minutes.",
    "ORIGINAL_ADVANCED")

# Advanced Mixed Mensuration
S = "Advanced Mixed Mensuration"
add(S, "Recasting: cylinder into spheres", "ADVANCED",
    "A solid cylinder of radius 6 cm and height 8 cm is melted and recast into spheres of radius 2 cm. How many complete spheres are formed?",
    "27", ["9", "18", "36"],
    "Cylinder volume = pi x 6^2 x 8 = 288pi. One sphere volume = (4/3)pi x 2^3 = 32pi/3. Number = 288pi/(32pi/3) = 27.",
    "ORIGINAL_ADVANCED")
add(S, "Combined solids: cylinder and hemisphere", "ADVANCED",
    "A solid consists of a cylinder of radius 3 cm and height 10 cm surmounted by a hemisphere of the same radius. Find its total volume in terms of pi.",
    "108pi cu cm", ["99pi cu cm", "90pi cu cm", "117pi cu cm"],
    "Cylinder volume = pi x 3^2 x 10 = 90pi. Hemisphere volume = (2/3)pi x 3^3 = 18pi. Total = 90pi + 18pi = 108pi cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Volume conservation: sphere into cylinder", "ADVANCED",
    "A metal sphere of radius 3 cm is melted to make a cylinder of radius 1 cm. What is the cylinder's height?",
    "36 cm", ["12 cm", "18 cm", "27 cm"],
    "Equate volumes: (4/3)pi x 3^3 = pi x 1^2 x h. Thus h = 36 cm.",
    "ORIGINAL_ADVANCED")
add(S, "Ratio of sphere volumes", "ADVANCED",
    "Two spheres have radii in the ratio 2:3. What is the ratio of their volumes?",
    "8:27", ["2:3", "4:9", "16:81"],
    "Sphere volume is proportional to the cube of radius. The volume ratio is 2^3:3^3 = 8:27.",
    "ORIGINAL_ADVANCED")
add(S, "Hollow cuboid: material volume", "ADVANCED",
    "A closed hollow cuboidal block has external dimensions 20 cm by 12 cm by 10 cm and a uniform wall thickness of 1 cm. Find the volume of material.",
    "960 cu cm", ["2,400 cu cm", "1,440 cu cm", "840 cu cm"],
    "Internal dimensions are 18 cm by 10 cm by 8 cm. Material volume = outer volume - inner void = 20x12x10 - 18x10x8 = 2400-1440 = 960 cu cm.",
    "ORIGINAL_ADVANCED")
add(S, "Cost of painting a cube", "ADVANCED",
    "A closed cube of edge 4 m is painted on all faces at Rs 15 per square metre. Find the total cost.",
    "Rs 1,440", ["Rs 960", "Rs 240", "Rs 3,600"],
    "TSA = 6x4^2 = 96 sq m. Cost = 96x15 = Rs 1,440.")
add(S, "Open tank: painting cost", "ADVANCED",
    "An open rectangular tank is 5 m long, 3 m wide and 2 m deep. What is the internal area to be waterproofed at Rs 20 per sq m?",
    "Rs 940", ["Rs 680", "Rs 700", "Rs 1,240"],
    "Open top: inside area = base + four walls = (5x3)+2(5x2)+2(3x2)=15+20+12=47 sq m. Cost = 47x20 = Rs 940.",
    "ORIGINAL_ADVANCED")
add(S, "Capacity and unit conversion", "INTERMEDIATE",
    "A rectangular water tank measures 250 cm by 120 cm by 100 cm internally. What is its capacity in litres?",
    "3,000 L", ["30,000 L", "300 L", "300,000 L"],
    "Volume = 250x120x100 = 3,000,000 cu cm. Since 1 L = 1,000 cu cm, capacity = 3,000 L.",
    "ORIGINAL_ADVANCED")
add(S, "Cylinder and cone volume ratio", "ADVANCED",
    "A cone and a cylinder have equal base radii and equal heights. What is the ratio of cone volume to cylinder volume?",
    "1:3", ["1:2", "2:3", "3:1"],
    "Cone volume = (1/3)pi r^2h while cylinder volume = pi r^2h. Their ratio is 1:3.")
add("2D Mensuration", "2D unit conversion and area", "INTERMEDIATE",
    "A rectangular sheet is 2.4 m long and 75 cm wide. Find its area in square centimetres.",
    "18,000 sq cm", ["1,800 sq cm", "180,000 sq cm", "18 sq cm"],
    "Convert 2.4 m to 240 cm. Area = 240x75 = 18,000 sq cm.")

# Validate bank size and unique question text before writing.
assert len(questions) == 220, len(questions)
question_texts = [q["q"].strip().lower() for q in questions]
assert len(set(question_texts)) == len(question_texts), "duplicate question text"
for question in questions:
    assert len(question["options"]) == 4, question["id"]
    assert len(set(question["options"])) == 4, f"{question['id']}: {question['q']} {question['options']}"
    assert question["options"].count(question["options"][question["answer"]]) == 1, question["id"]

# Add section assignments accurately: questions were added to the named sections in order.
section_counts = {}
for q in questions:
    section_counts[q["topic"]] = section_counts.get(q["topic"], 0) + 1

payload = {
    "id": "geometry-cds-capf-180",
    "title": "GEOMETRY - CDS + CAPF 220-Question Bank",
    "subtitle": "Original competitive-level Geometry and Mensuration practice for CDS and CAPF AC",
    "sourceType": "PRACTICE",
    "exam": "CDS + CAPF AC",
    "paperType": "PRACTICE",
    "contentMode": "INTERNAL",
    "source": "Original CDS/CAPF-oriented practice questions",
    "verificationStatus": "PRACTICE - no REAL_PYQ claims; numerical answers and explanations independently checked",
    "sourceLabel": "ORIGINAL_ADVANCED_AND_PRACTICE",
    "realPyqCount": 0,
    "capfPyqCount": 0,
    "sections": [],
}

for name, code, count in sections:
    group = [q for q in questions if q["topic"] == name]
    assert len(group) == count, (name, len(group), count)
    payload["sections"].append({"name": name, "questions": group})

OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUTPUT), "count": len(questions), "topics": section_counts}, indent=2))
