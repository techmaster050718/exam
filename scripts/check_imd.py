"""Run from the site root. Check published IMD stems independently of their builder."""
import hashlib
import itertools
import json
import math
import operator
import re
import sqlite3
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path("data/imd")
REPORTS = Path("reports")
ORDER = ["cs", "lr", "qa", "en", "ga", "met", "org", "ph", "ec"]


@lru_cache(None)
def read(path):
    return json.loads(Path(path).read_text())


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def resolve(row):
    if not row.get("origin"):
        return row
    file, s, i, uid = row["origin"]
    q = read(file)["sections"][s]["questions"][i]
    assert q.get("id") == uid
    result = {**q, **row}
    if "keyfile" in row:
        entry = next(a for a in read(row["keyfile"])["answers"] if a["id"] == uid)
        answer = "ABCD".index(entry["correct_answer"])
        assert q["options"][answer] == entry["correct_option"]
        result.update(answer=answer, explanation=entry["explanation"])
    return result


def figures(q):
    svg = ElementTree.parse(q["img"])
    bits = "".join("1" if e.get("fill") == "#00778c" else "0" for e in svg.iter()
                   if e.tag.endswith("rect") and e.get("width") != "100%")
    assert len(bits) == 45
    grids = [{divmod(i, 3) for i, v in enumerate(bits[j:j + 9]) if v == "1"} for j in range(0, 45, 9)]
    assert len(set(map(frozenset, grids))) == 5
    target, *options = grids
    if q["topic"] == "Embedded figures":
        matches = [g for g in options if target < g and len(g) == 5]
    else:
        transform = {"Mirror image": lambda x,y: (x, 2-y), "Water image": lambda x,y: (2-x, y),
                     "Rotation": lambda x,y: (y, 2-x)}[q["topic"]]
        matches = [g for g in options if g == {transform(*p) for p in target}]
    assert len(matches) == 1
    return "ABCD"[options.index(matches[0])]


def faults(pages, policy):
    # Optimal uses exhaustive state minimisation, independent of the greedy eviction rule.
    @lru_cache(None)
    def minimum(i, cache):
        if i == len(pages):
            return 0
        page = pages[i]
        if page in cache:
            return minimum(i+1, cache)
        if len(cache) < 3:
            return 1 + minimum(i+1, cache | {page})
        return 1 + min(minimum(i+1, cache - {p} | {page}) for p in cache)
    if policy == "Optimal":
        return minimum(0, frozenset())
    timestamps = {}
    misses = 0
    for i, page in enumerate(pages):
        if page not in timestamps:
            misses += 1
            if len(timestamps) == 3:
                del timestamps[min(timestamps, key=timestamps.get)]
            timestamps[page] = i
        elif policy == "LRU":
            timestamps[page] = i
    return misses


def computer(q, t, s, n):
    a,b,c,d,e,f = (n + [0]*6)[:6]
    if t == "SQL":
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE T(id INTEGER,g TEXT,x INTEGER)")
            for line in q["passage"].splitlines()[1:]:
                i, group, x = line.split()
                db.execute("INSERT INTO T VALUES(?,?,?)", (int(i),group,None if x=="NULL" else int(x)))
            query = s.splitlines()[-1]
            assert query.startswith("SELECT ")
            return db.execute(query).fetchone()[0]
    if t == "Page replacement":
        return faults(n, s.split("use ")[1].split(".")[0])
    if t == "Disk scheduling":
        rest = n[1:]
        distance = 0
        while rest:
            if "FCFS" in s:
                dest = rest[0]
            elif "SSTF" in s:
                dest = min(rest,key=lambda x:(abs(x-a),x))
            else:
                dest = min((x for x in rest if x >= a),default=max(rest))
            distance += abs(dest-a)
            rest.remove(dest)
            a = dest
        return distance
    if t == "Stack arithmetic":
        stack = []
        for token in s.split("expression ")[1].split(" using")[0].split():
            if token.isdigit():
                stack.append(int(token))
            else:
                right = stack.pop()
                stack.append({"+":operator.add, "-":operator.sub, "*":operator.mul}[token](stack.pop(), right))
        return stack.pop()
    if t == "Binary arithmetic":
        x,y = (int(v,2) for v in re.findall("[01]{8}", s))
        value = x+y if "sum" in s else x-y if "difference" in s else x*y
        return format(value & 255, "08b")
    if t == "Number systems":
        return int(s.split()[2], 16 if "hexadecimal" in s else 8)
    if t == "Subnetting":
        n = list(map(int, re.findall("[0-9]+", s)))
        e = n[-1]
        ip = sum(octet << (24-8*i) for i,octet in enumerate(n[:4]))
        network = ip >> (32-e) << (32-e)
        return ".".join(str(v) for v in network.to_bytes(4,"big"))
    if t == "Graphs":
        edges = {frozenset([u,v]): int(w) for u,v,w in re.findall(r"([A-E])([A-E])=(\d+)", s)}
        routes = [("A",)+p+("E",) for k in range(4) for p in itertools.permutations("BCD",k)]
        return min(sum(edges.get(frozenset((x,y)),math.inf) for x,y in zip(r,r[1:])) for r in routes)
    if t == "Sorting":
        return sum(v > w for v,w in itertools.combinations(n,2))
    if t == "CPU scheduling":
        return sum(min(i,j) for i,j in itertools.combinations(n,2))
    if t == "Engineering mathematics":
        if "matrix" in s:
            return a*d-c*b
        return 100*(1-(math.comb(a,2)+math.comb(b,2))/math.comb(a+b,2))
    if t == "Digital logic":
        return int("".join("1" if x!=y else "0" for x,y in zip(*re.findall("[01]{8}",s))),2)
    if t == "Complexity":
        return a * (c-1).bit_length()
    if t == "Paging":
        return (c << (a.bit_length()-1)) | (b & (a-1)) if "Logical" in s else (c*(a+b)+(100-c)*(a+2*b))/100
    if t == "Cache":
        return c//b % a if "empty" in s else (b*d+(b+c)*(100-d))/100
    if t == "Database storage":
        return math.ceil(d/((b-c)//a)) if "Unspanned" in s else b*((a-1)//c+1)
    if t == "File allocation":
        return a+b//c if "indirect" in s else a+b
    if t == "GIS scale":
        return b*c/100 if "road" in s else (a*d/100)*(b*d/100)/10000
    if t == "SQL cardinality":
        return a*b+c
    if t == "Assembly":
        return b-a if "branch" in s else ((a+b+c-1)//c)*c
    if t == "Floating point":
        return 2**c/(2**(a-1))
    if t == "Topology":
        return math.comb(a+b,2)-math.comb(a,2)
    if t == "Free space":
        return (a+7)//8
    return {
        "Fragmentation":math.ceil(b/a)*a-b, "Segmentation":a+b-1,
        "Allocation":b-e, "Virtual memory":(2**a//b)*c/1024 if t=="Virtual memory" else 0,
        "I/O":(a-1)//b+1, "Raster GIS":a*b*c*d//8, "Processor timing":a*b/c*1000 if c else 0,
        "Storage":a*b*c*d/1024, "Protection":(a*b*c+7)//8, "Synchronisation":a-b+c,
        "Network protocols":(a-1)//b+1, "Link timing":8*a/b, "Switching":b*(8*a/c+d) if c else 0,
        "Web protocols":(a+1)*b, "Backup and recovery":b-a+1, "GIS coordinates":a+b+c-d,
        "GIS analysis":a*b*b, "GIS topology":b-a+1, "C arrays":c+(a*d+e)*b,
        "FORTRAN":a*(d-1)+c-1, "Unix":a, "Assemblers":a*b+c*d+e,
        "Operating systems":a+max(b,c,d), "Pipelining":a+b+c-1
    }[t]


def aptitude(t, s, n):
    a,b,c,d,e,f = (n+[0]*6)[:6]
    if t == "Number series":
        ratio = (c-b)//(b-a)
        return d+(d-c)*ratio
    if t == "Coding":
        word = s.split()[1].strip(",")
        return "".join(chr(65+(ord(ch)-65+a)%26) for ch in word[::-1])
    if t == "Arrangements":
        return (a-1)*2*math.factorial(a-2)
    if t == "Cubes":
        return sum(sum(v in (0,size-1) for v,size in zip(pt,n)) == 1
                   for pt in itertools.product(*(range(size) for size in n)))
    if t == "Clock":
        return abs((a%12*30+b/2-b*6+180)%360-180)
    if t == "Number system":
        return next(i for i in itertools.count(c+1) if i%a==i%b==0)
    if t == "Geometry":
        return a*b/(a+b+math.hypot(a,b))
    if t == "Trigonometry":
        return c*(a/b+b/a)
    if t == "Data interpretation":
        return sum(n[1::2])*100/sum(n[::2])
    if t == "Relative speed":
        return (a+b)*3.6/(c+d)
    if t == "Pipes":
        return a*b*c/(a*c+b*c-a*b)
    if t == "Time and work":
        return (a*b-a-b)/a
    if t == "Analogies" or t == "Analogy":
        return d*d+e*e
    if t == "Numerical operations":
        return a*c+d-b*(a*e+f)
    return {
        "Ranking":a-c-b, "Venn diagrams":2*(a-d)-b-c, "Paper folding":b<<a,
        "Directions":abs(a-c)+abs(b-d), "Calendar":b//7, "Algebra":a*(a*a-3*b),
        "Profit and loss":a*(1+b/100)*(1-c/100)-a,
        "Percentage":100-100*(100-b)/(100+a), "Mixtures":a-a*b/c if c else 0,
        "Compound interest":(a+a*b/100-d)*(1+c/100),
        "Simple interest":b*d/(c*12) if c else 0, "Ratio":(max(b,c,d)-min(b,c,d))*a/(b+c+d),
        "Mensuration":(3*a*a*b)//(c*c*d) if d else 0, "Average":(a*b+d-c)/a
    }[t]


def science(t, n):
    a,b,c,d = (n+[0]*4)[:4]
    formulas = {
        "Kinematics":lambda:(a+(a+b*c))*c/2, "Work and energy":lambda:a*(c-b)*(c+b)/2,
        "Momentum":lambda:b/(1+c/a), "Rotational mechanics":lambda:.5*a*b*b*c,
        "Gravitation":lambda:a/(1+b)**2, "Fluids":lambda:a*b**2/c**2,
        "Hydrostatics":lambda:a*b*c/1000, "Thermodynamics":lambda:a-b,
        "Heat engines":lambda:(a-b)*100/a, "Optics":lambda:1/(1/a-1/b), "Waves":lambda:b*c/(2*a),
        "Electrostatics":lambda:a*c+b*c, "Modern physics":lambda:a*(.5**b),
        "Oscillations":lambda:500*a*(b/100)**2, "Matrices":lambda:a*a+b*c+c*b+d*d,
        "Vectors":lambda:sum(x*y for x,y in zip([a,-b,c],n[3:])),
        "Interference":lambda:1e-6*a*(b*1000)/c, "Electricity":lambda:a-a*b/(b+c),
        "Sound":lambda:a*b/2, "Kinetic theory":lambda:b*c/a,
        "Resistor networks":lambda:c+1/(1/a+1/b), "Thevenin equivalent":lambda:a/b,
        "Diodes":lambda:(c-a)/b, "Zener regulation":lambda:(b-a)/c-d,
        "BJT":lambda:a*b+b, "Amplifiers":lambda:1/(1/a+b),
        "AC circuits":lambda:abs(complex(a,b-c)), "Resonance":lambda:a/b,
        "Three phase":lambda:abs(a-complex(-a/2,math.sqrt(3)*a/2)),
        "Digital conversion":lambda:1000*c*(.5**a), "Counters":lambda:b*(.5**a),
        "Amplitude modulation":lambda:2*a*(b/200)**2, "Frequency modulation":lambda:2*a+2*b,
        "Sampling":lambda:c*(2*a+2*a*b/100), "Antennas":lambda:150/a,
        "Transmission lines":lambda:abs((b/a-1)/(b/a+1)),
        "RC transients":lambda:c*a*b, "PCM":lambda:a*b*c+b, "Inductors":lambda:b/(c/a),
        "Logic circuits":lambda:sum(i.bit_count()==b for i in range(2**a)),
        "Temperature lapse":lambda:a-b*c/1000, "Relative humidity":lambda:b*100/a,
        "Rainfall":lambda:a*1e6*b/1000*c/100, "Heat balance":lambda:a-a*b/100-c,
        "Cloud motion":lambda:math.hypot(a*60/c,b*60/c), "Ensemble prediction":lambda:100-b*100/a,
        "Atmospheric pressure":lambda:a*b*c/100, "Radar sampling":lambda:a*b*b,
        "Forecast verification":lambda:a*100/(a+b+c), "Climate normals":lambda:a*100/b-100,
        "Latent heat":lambda:a*b*c, "Pressure tendency":lambda:(a-b)*3/c,
        "Rain gauge":lambda:10*b/a, "Pressure calibration":lambda:a-b,
        "Anemometer":lambda:a+b*c/d, "AWS telemetry":lambda:a*b*c*12,
        "Radiosonde":lambda:a+60*c*b, "Ceilometer":lambda:a*b/2, "Pyranometer":lambda:a*c/b,
        "Weather radar":lambda:b/(2*a)
    }
    return formulas[t]()


def solve(q):
    s,t = q['q'],q['topic']
    k = q['id'].split("-")[1]
    method = q['auditMethod']
    if method == "coordinate transform":
        return figures(q)
    if method in {"editorial","canonical","compiled"}:
        return None
    n = [float(x) if '.' in x else int(x) for x in re.findall(r'[0-9]+(?:\.[0-9]+)?',s)]
    if k=="CS":
        return computer(q,t,s,n)
    if k in {"LR","QA"}:
        return aptitude(t,s,n)
    return science(t,n)


def answer(q):
    return q["options"][q["answer"]]


if __name__ == "__main__":
    for k in ORDER:
        failures = Counter()
        for row in read(ROOT / "banks" / (k+".json")).values():
            q = resolve(row)
            try:
                value = solve(q)
                if value is None or str(value)==answer(q) or abs(float(value)-float(answer(q))) < .00500001:
                    continue
            except Exception as error:
                value = repr(error)
            if failures[q['topic']]==0:
                print(q['id'],q['q'][:135],answer(q),value)
            failures[q["topic"]] += 1
        print(k,failures)
