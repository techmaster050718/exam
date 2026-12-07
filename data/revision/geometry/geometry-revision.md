# GEOMETRY — CDS + CAPF Revision Notes

**Geometry command map**
- Use angle sums and linear relationships before introducing algebra.
- In triangles, identify side and angle relationships before applying Pythagoras or similarity.
- In circles, mark radius, tangent and chord relationships before writing equations.
- In coordinate geometry, use distance, midpoint and slope formulas consistently.
- In mensuration, separate perimeter, area and sector fractions.

## 1. Basic Geometry

| Relationship | Property |
|---|---|
| Complementary angles | Sum is 90 degrees |
| Supplementary angles | Sum is 180 degrees |
| Linear pair | Adjacent and supplementary |
| Vertically opposite angles | Equal |
| Angles around a point | Sum is 360 degrees |

A transversal forms corresponding, alternate interior, alternate exterior and co-interior angle pairs. When the two lines are parallel:
- Corresponding angles are equal.
- Alternate interior and alternate exterior angles are equal.
- Co-interior angles are supplementary.

## 2. Triangle Essentials

| Property | Formula / Rule |
|---|---|
| Angle sum | A + B + C = 180 degrees |
| Exterior angle | Equals sum of two opposite interior angles |
| Triangle inequality | Sum of any two sides is greater than the third side |
| Pythagoras theorem | h^2 = a^2 + b^2 in a right triangle |
| Equilateral area | sqrt(3)/4 x side^2 |
| Area | 1/2 x base x perpendicular height |
| Similar area ratio | (corresponding side ratio)^2 |

Common triangles:
- 30-60-90 sides: x : x sqrt(3) : 2x.
- 45-45-90 sides: x : x : x sqrt(2).

Centres:
- Centroid: intersection of medians.
- Orthocentre: intersection of altitudes.
- Incentre: intersection of internal angle bisectors; centre of the incircle.
- Circumcentre: intersection of perpendicular bisectors; centre of the circumcircle.

## 3. Quadrilaterals and Polygons

| Shape | Essential properties |
|---|---|
| Parallelogram | Opposite sides parallel and equal; opposite angles equal |
| Rectangle | Parallelogram with four right angles |
| Rhombus | Four equal sides; diagonals perpendicular and bisect angles |
| Square | Equal sides and four right angles |
| Trapezium | One pair of parallel sides |
| Kite | Two pairs of adjacent equal sides |

Polygon formulas:
- Interior-angle sum: (n - 2) x 180 degrees.
- Exterior-angle sum: 360 degrees.
- Each exterior angle of a regular n-gon: 360/n.
- Each interior angle of a regular n-gon: (n - 2)180/n.
- Number of diagonals: n(n - 3)/2.

## 4. Circle Theorems

- Radius perpendicular to tangent at the point of contact.
- Equal chords are equidistant from the centre.
- Perpendicular from the centre bisects a chord.
- Angle at the centre is twice the angle at the circumference subtended by the same arc.
- Angles in the same segment are equal.
- Angle in a semicircle is 90 degrees.
- Opposite angles of a cyclic quadrilateral are supplementary.
- Tangent segments drawn from the same external point are equal.

Useful formulas:
- Circumference: 2 pi r.
- Area: pi r^2.
- Arc length: (theta/360) x 2 pi r.
- Sector area: (theta/360) x pi r^2.

## 5. Coordinate Geometry

| Quantity | Formula |
|---|---|
| Distance | sqrt((x2-x1)^2 + (y2-y1)^2) |
| Midpoint | ((x1+x2)/2, (y1+y2)/2) |
| Section formula | ((mx2+nx1)/(m+n), (my2+ny1)/(m+n)) |
| Slope | (y2-y1)/(x2-x1), if x1 != x2 |
| Triangle area | 1/2 |x1(y2-y3)+x2(y3-y1)+x3(y1-y2)| |

- Parallel lines have equal slopes.
- Perpendicular lines have slopes m1 x m2 = -1.
- Three points are collinear when the area of their triangle is zero.
- If a line is y = mx + c, m is the slope and c is the y-intercept.

## 6. 2D Mensuration

| Figure | Area |
|---|---|
| Square | side^2 |
| Rectangle | length x breadth |
| Triangle | 1/2 x base x height |
| Parallelogram | base x height |
| Rhombus | (d1 x d2)/2 |
| Trapezium | (a+b)h/2 |
| Circle | pi r^2 |
| Semicircle | pi r^2/2 |
| Quadrant | pi r^2/4 |

For composite figures:
1. Divide the figure into non-overlapping standard shapes.
2. Add areas for enclosed parts.
3. Subtract an overlapping or missing region.
4. Keep units consistent and use pi = 22/7 only if specified.

## 7. 3D Mensuration — Formula Guide

**Notation and units**
- CSA is curved surface area; LSA is lateral surface area; TSA is total surface area.
- Surface area is measured in square units (cm^2, m^2); volume is measured in cubic units (cm^3, m^3).
- 1 cm^3 = 1 mL; 1,000 cm^3 = 1 L; 1 m^3 = 1,000 L.
- r is radius, d is diameter (d = 2r), h is perpendicular/vertical height, and l is slant height.
- Convert all lengths to the same unit before calculating.

### Cube

```text
       +------+
      /      /|
     +------+ |
     |      | +
     |      |/
     +------+
       edge a
```

| Quantity | Formula |
|---|---|
| Volume | a^3 |
| LSA | 4a^2 |
| TSA | 6a^2 |
| Face diagonal | a sqrt(2) |
| Space diagonal | a sqrt(3) |

Here a is the edge length. If a = 4 cm, volume = 64 cm^3 and TSA = 96 cm^2.

**Common mistake:** LSA excludes the top and bottom; TSA includes all six faces. A diagonal is not an edge.
**Quick check:** All cube edges are equal, and each face is a square.

### Cuboid

```text
        +----------+
       /          /|
      +----------+ |
      |          | | h
      |          | +
      |          |/
      +----------+
        length l, breadth b
```

| Quantity | Formula |
|---|---|
| Volume | lbh |
| LSA | 2h(l+b) |
| TSA | 2(lb+bh+hl) |
| Face diagonal of l-by-b face | sqrt(l^2+b^2) |
| Space diagonal | sqrt(l^2+b^2+h^2) |

For l = 4 cm, b = 3 cm, h = 2 cm: volume = 24 cm^3; TSA = 52 cm^2; space diagonal = sqrt(29) cm.

**Common mistake:** Capacity is volume, not surface area. Convert cubic units to litres only after finding volume.
**Quick check:** TSA is the sum of three pairs of equal opposite rectangular faces.

### Cylinder

```text
       _________
     /           \
    |             | h
    |             |
     \___________/
          r
```

| Quantity | Formula |
|---|---|
| CSA | 2 pi r h |
| TSA, closed cylinder | 2 pi r(h+r) |
| Open at one end | 2 pi r h + pi r^2 |
| Volume | pi r^2 h |
| Hollow-cylinder material volume | pi h(R^2-r^2) |

Here r is the radius, R is the outer radius of a hollow cylinder, and h is its height or pipe length. For r = 3 cm and h = 5 cm, volume = 45pi cm^3.

**Common mistake:** An open-top vessel has no top circle in its surface area. For a hollow pipe, subtract the inner void.
**Quick check:** Closed = curved area + two ends; open at one end = curved area + one end.

### Cone

```text
          /\
         /  \
        / |h \
       /  |   \
      /___|____\
          r
       slant l
```

| Quantity | Formula |
|---|---|
| Slant height | l = sqrt(r^2+h^2) |
| CSA | pi r l |
| TSA | pi r(l+r) |
| Volume | (1/3)pi r^2h |

For r = 3 cm and h = 4 cm, slant height l = 5 cm; CSA = 15pi cm^2 and volume = 12pi cm^3.

**Common mistake:** Use vertical height in the volume formula and slant height in the curved-area formula.
**Quick check:** A cone's slant height, radius and vertical height form a right triangle.

### Sphere

```text
        .-''''-.
      .'   |r   '.
     /     O------\
     \           /
      '.       .'
        '-...-'
```

| Quantity | Formula |
|---|---|
| Surface area | 4 pi r^2 |
| Volume | (4/3)pi r^3 |

Here r is the radius from centre O to the surface. If r = 3 cm, surface area = 36pi cm^2 and volume = 36pi cm^3.

**Common mistake:** Doubling radius multiplies surface area by 4 and volume by 8.
**Quick check:** A sphere has no flat faces, so its curved area is its total surface area.

### Hemisphere

```text
        .------.
     .-'        '-.
    /              \
   +----------------+
       flat base
```

| Quantity | Formula |
|---|---|
| Curved surface area | 2 pi r^2 |
| Total surface area, including base | 3 pi r^2 |
| Volume | (2/3)pi r^3 |

For r = 3 cm, CSA = 18pi cm^2, TSA = 27pi cm^2 and volume = 18pi cm^3.

**Common mistake:** Add the circular base only for total surface area of a solid hemisphere.
**Quick check:** Hemisphere volume and curved area are each half the corresponding sphere quantity.

### Frustum of a Cone

```text
          ______
         /      \
        /        \  r
       /          \
      /____________\
            R
         vertical h
```

| Quantity | Formula |
|---|---|
| Slant height | s = sqrt(h^2+(R-r)^2) |
| CSA | pi(R+r)s |
| TSA | pi(R+r)s + pi R^2 + pi r^2 |
| Volume | (pi h/3)(R^2+r^2+Rr) |

R and r are the larger and smaller radii; h is vertical height; s is slant height. If R = 4 cm, r = 2 cm and h = 3 cm, s = sqrt(13) cm and volume = 28pi/3 cm^3.

**Common mistake:** The difference of the radii, not their sum, combines with vertical height to find slant height.
**Quick check:** The full cone is recovered when the top radius shrinks to zero.

### Prism

```text
       /\          /\
      /  \________/  \
     /____\      /____\
           length L
```

| Quantity | Formula |
|---|---|
| Volume | cross-sectional area x length |
| LSA | perimeter of cross-section x length |
| TSA | LSA + 2 x cross-sectional area |

For a triangular prism with a 3-4-5 right-triangle base and length 10 cm, base area = 6 cm^2, volume = 60 cm^3, LSA = 120 cm^2 and TSA = 132 cm^2.

**Common mistake:** Multiply the cross-sectional area by prism length for volume; do not use the triangle perimeter as its area.
**Quick check:** A prism has two congruent, parallel end faces.

### Square Pyramid

```text
          /\
         /  \
        / |h \
       /__|___\
      /_______\
       base a
```

| Quantity | Formula |
|---|---|
| Volume | (1/3) x base area x vertical height |
| Square-base volume | a^2h/3 |
| Lateral area | 2a l |
| Total area | a^2 + 2a l |
| Face slant height | sqrt(h^2+(a/2)^2) |

For base side a = 6 cm and vertical height h = 4 cm, face slant height = 5 cm; volume = 48 cm^3, LSA = 60 cm^2 and TSA = 96 cm^2.

**Common mistake:** Pyramid volume has the factor 1/3. Do not substitute face slant height for vertical height in the volume formula.
**Quick check:** A pyramid's volume is one-third of a prism with the same base area and vertical height.

## 8. Advanced Mixed Mensuration

- **Recasting/melting:** conserve volume; equate original volume with the sum of new-solid volumes.
- **Combined solids:** add component volumes. For exposed surface area, omit joined faces that are no longer exposed.
- **Dimension scaling:** area varies as the square of a scale factor; volume varies as its cube.
- **Tanks and pipes:** calculate required volume, then divide by the fill/drain rate; check compatible units and time units.
- **Painting/polishing:** select only the surfaces specified (inside/outside, open/closed, exposed/covered), then multiply by rate per unit area.
- **Hollow objects:** material volume = external volume - internal void volume.
- **Pathways/borders:** subtract inner area from outer area; check whether width is inside or outside.
- **Capacity:** 1 L = 1,000 cm^3 and 1 m^3 = 1,000 L.

## 9. Common CDS/CAPF Exam Traps

- Do not confuse a chord, radius and diameter.
- Do not mix side ratio with area ratio.
- Do not apply Pythagoras unless a right angle is established.
- Adjacent angles in a parallelogram are supplementary.
- Opposite angles in a parallelogram are equal.
- Interior and exterior angles of a polygon are supplementary.
- Tangent and radius meet at 90 degrees.
- CSA/LSA omit some faces; TSA includes all closed outer faces.
- Keep vertical height distinct from slant height.
- Area and perimeter have different units; volume has cubic units.
