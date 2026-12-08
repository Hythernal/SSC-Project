
"""Recalculate the archived workbook in Python using its translated formulas."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from functools import lru_cache
from html import escape
from itertools import product
from json import load
from math import exp, fsum, isfinite, log, sqrt
from operator import add, mul, sub, truediv
from pathlib import Path
import re
from statistics import median


@dataclass(frozen=True)
class FormulaError:
    code: str

    def __str__(self):
        return self.code


class FormulaFailure(Exception):
    def __init__(self, value):
        self.value = value
        super().__init__(str(value))


class Values(list):
    def __init__(self, items, rows=None):
        super().__init__(items)
        self.rows = len(self) if rows is None else rows


def fail(code):
    raise FormulaFailure(FormulaError(code))


def checked(value):
    if isinstance(value, FormulaError):
        raise FormulaFailure(value)
    return value


def is_number(value):
    return type(value) in (float, int)


def number(value):
    checked(value)
    if is_number(value):
        return value
    if value is None or value == "":
        return 0
    if type(value) is bool:
        return int(value)
    try:
        return float(value)
    except (ValueError, TypeError):
        fail("#VALUE!")


def text(value):
    checked(value)
    if value is None:
        return ""
    if type(value) is bool:
        return str(value).upper()
    if type(value) is float:
        return format(value, ".15g")
    return str(value)


def comparable(a, b):
    checked(a)
    checked(b)
    if a is None:
        a = "" if isinstance(b, str) else 0
    if b is None:
        b = "" if isinstance(a, str) else 0

    def key(v):
        if isinstance(v, str):
            return 1, v.casefold()
        if type(v) is bool:
            return 2, v
        return 0, v

    return key(a), key(b)


def compare(op, a, b):
    a, b = comparable(a, b)
    if op == "=":
        return a == b
    if op == "<>":
        return a != b
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    if op == ">":
        return a > b
    return a >= b


def mapped(fn, *args):
    arrays = [v for v in args if isinstance(v, Values)]
    if arrays:
        size = len(arrays[0])
        if any(len(v) != size for v in arrays):
            fail("#VALUE!")
        return Values(
            (mapped(fn, *(v[i] if isinstance(v, Values) else v for v in args)) for i in range(size)),
            rows=arrays[0].rows,
        )
    try:
        return fn(*args)
    except FormulaFailure as e:
        return e.value
    except ZeroDivisionError:
        return FormulaError("#DIV/0!")
    except (ValueError, OverflowError):
        return FormulaError("#NUM!")


def power(x, y):
    if x == 0 and y == 0:
        fail("#NUM!")
    value = x**y
    if isinstance(value, complex):
        fail("#NUM!")
    return value


_ARITHMETIC = {"+": add, "-": sub, "*": mul, "/": truediv, "^": power}


def binary(op, a, b):
    if op in _ARITHMETIC:
        return mapped(lambda l, r: _ARITHMETIC[op](number(l), number(r)), a, b)
    if op == "&":
        return mapped(lambda l, r: text(l) + text(r), a, b)
    return mapped(lambda l, r: compare(op, l, r), a, b)


def truth(value):
    checked(value)
    if isinstance(value, str):
        fail("#VALUE!")
    return bool(value)


def flat(args):
    for item in args:
        if isinstance(item, Values):
            yield from item
        else:
            yield item


def numeric(args, ignore_errors=False):
    out = []
    for value in flat(args):
        if not ignore_errors:
            checked(value)
        if is_number(value):
            out.append(value)
    return out


def average(values):
    if not values:
        fail("#DIV/0!")
    return fsum(values) / len(values)


def deviation_sum(values):
    center = average(values)
    return fsum((v - center)**2 for v in values)


def linear_regression(x, y):
    """Ordinary least squares with an intercept. Return slope, intercept and R²."""
    if len(x) != len(y) or len(x) < 2:
        fail("#DIV/0!")
    mean_x, mean_y = average(x), average(y)
    sxx = fsum((i - mean_x)**2 for i in x)
    syy = fsum((i - mean_y)**2 for i in y)
    sxy = fsum((i - mean_x) * (j - mean_y) for i, j in zip(x, y))
    if not sxx:
        fail("#DIV/0!")
    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    r_squared = min(1.0, sxy**2 / (sxx * syy)) if syy else None
    return slope, intercept, r_squared


def numeric_pairs(a, b):
    aa, bb = list(flat([a])), list(flat([b]))
    if len(aa) != len(bb):
        fail("#N/A")
    return [(x, y) for x, y in zip(aa, bb) if is_number(checked(x)) and is_number(checked(y))]


def round_excel(value, digits):
    return float(Decimal(str(number(value))).quantize(Decimal(1).scaleb(-int(number(digits))), rounding=ROUND_HALF_UP))


def match_criteria(value, criteria):
    if isinstance(value, FormulaError):
        return False
    if isinstance(criteria, str):
        match = re.match(r"^(<=|>=|<>|=|<|>)(.*)$", criteria)
        op, operand = match.groups() if match else ("=", criteria)
        try:
            operand = float(operand)
        except ValueError:
            pass
        return compare(op, value, operand)
    return compare("=", value, criteria)


def function(name, *args):
    if name == "ISNUMBER":
        return is_number(args[0])
    if name == "COUNT":
        return len(numeric(args, ignore_errors=True))
    if name == "NA":
        return FormulaError("#N/A")
    if name in {"AND", "OR"}:
        booleans = [truth(v) for v in flat(args)]
        return all(booleans) if name == "AND" else any(booleans)
    if name == "NOT":
        return not truth(args[0])
    if name in {"LN", "EXP", "SQRT", "ABS"}:
        fn = {"LN": log, "EXP": exp, "SQRT": sqrt, "ABS": abs}[name]
        return mapped(lambda v: fn(number(v)), args[0])
    if name == "POWER":
        return binary("^", *args)
    if name == "ROUND":
        return round_excel(*args)
    if name == "TEXT":
        value, format_code = args
        decimals = len(format_code.split(".", 1)[1]) if "." in format_code else 0
        return f"{round_excel(value, decimals):.{decimals}f}"
    if name == "CHAR":
        return chr(int(number(args[0])))
    if name in {"SLOPE", "INTERCEPT", "RSQ", "SUMXMY2"}:
        pairs = numeric_pairs(*args)
        if name == "SUMXMY2":
            return fsum((a - b)**2 for a, b in pairs)
        y, x = zip(*pairs) if pairs else ([], [])
        slope, intercept, r_squared = linear_regression(x, y)
        if name == "RSQ":
            if r_squared is None:
                fail("#DIV/0!")
            return r_squared
        return slope if name == "SLOPE" else intercept
    if name == "SUMPRODUCT":
        arr = args[0]
        for other in args[1:]:
            arr = mapped(lambda a, b: (a if is_number(checked(a)) else 0) * (b if is_number(checked(b)) else 0), arr, other)
        return fsum(numeric([arr]))
    if name == "ROWS":
        return args[0].rows
    if name == "INDEX":
        seq, idx = args
        idx = int(number(idx))
        if not 1 <= idx <= len(seq):
            fail("#REF!")
        return seq[idx-1]
    if name == "MATCH":
        value, seq, kind = args
        if kind == 0:
            candidates = [i for i, other in enumerate(seq, 1) if compare("=", other, value)]
            if candidates:
                return candidates[0]
        elif kind == 1:
            candidates = [i for i, other in enumerate(seq, 1) if compare("<=", other, value)]
            if candidates:
                return candidates[-1]
        else:
            raise ValueError(f"Unknown MATCH mode {kind}")
        fail("#N/A")
    if name == "COUNTIF":
        seq, criteria = args
        return sum(match_criteria(x, criteria) for x in seq)
    if name == "SUMIF":
        seq, criteria, amounts = args
        selected = Values(a for x, a in zip(seq, amounts) if match_criteria(x, criteria))
        return fsum(numeric([selected]))
    if name == "MINIFS":
        amounts, seq, criteria = args
        return min(numeric([Values(a for x, a in zip(seq, amounts) if match_criteria(x, criteria))]), default=0)
    orig = numeric(args)
    if name == "SUM":
        return fsum(orig)
    if name == "DEVSQ":
        return deviation_sum(orig)
    if name == "AVERAGE":
        return average(orig)
    if name == "MIN":
        return min(orig, default=0)
    if name == "MAX":
        return max(orig, default=0)
    if name == "MEDIAN":
        return median(orig) if orig else 0
    raise ValueError(f"Function not translated: {name}")


def column_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - ord("A") + 1
    return n


def column_name(n):
    name = ""
    while n:
        n, i = divmod(n-1, 26)
        name = chr(65+i) + name
    return name


@lru_cache(maxsize=None)
def area(address):
    a, _, b = address.replace("$", "").partition(":")
    xm, ym = re.fullmatch(r"([A-Z]+)(\d+)", a).groups()
    xM, yM = re.fullmatch(r"([A-Z]+)(\d+)", b or a).groups()
    return int(ym), int(yM), column_index(xm), column_index(xM)


@lru_cache(maxsize=None)
def coordinates(address):
    r0, r1, c0, c1 = area(address)
    return tuple(f"{column_name(c)}{r}" for r, c in product(range(r0, r1+1), range(c0, c1+1)))


@dataclass
class Table:
    header: list
    rows: list
    caption: str = ""

    def _repr_html_(self):
        def row(values, tag):
            return "<tr>" + "".join(f"<{tag}>{escape(pretty(v))}</{tag}>" for v in values) + "</tr>"
        caption = f"<caption>{escape(self.caption)}</caption>" if self.caption else ""
        return f"<table>{caption}<thead>{row(self.header,'th')}</thead><tbody>" + "".join(row(r,'td') for r in self.rows) + "</tbody></table>"

    def __repr__(self):
        return self.caption + "\n" + "\n".join(" | ".join(pretty(v) for v in row) for row in [self.header, *self.rows])


def pretty(v):
    if v is None or v == "":
        return "—"
    if isinstance(v, float):
        return f"{v:.6g}"
    return str(v)


@lru_cache(maxsize=None)
def compiled(expression):
    return compile(expression, "<translated worksheet formula>", "eval")


class WorkbookModel:
    """Immutable worksheet snapshot with editable input overrides and recalculation."""

    def __init__(self, snapshot, overrides=None):
        self.snapshot = snapshot
        self.sheets = snapshot["sheets"]
        self.overrides = overrides or {}
        self.cache = {}
        self.active = set()
        for (sheet, address), value in self.overrides.items():
            if sheet not in self.sheets:
                raise KeyError(f"Unknown sheet: {sheet}")
            coordinates(address)
            if address in self.sheets[sheet]["formulas"] or ":" in address:
                raise ValueError(f"Override a single input cell: {sheet}!{address}")
            if value is not None and type(value) not in (int, float, str, bool):
                raise TypeError("Input overrides require a number, string, Boolean, or None.")
            if isinstance(value, float) and not isfinite(value):
                raise ValueError(f"Enter a finite numerical value for {sheet}!{address}.")

    @classmethod
    def from_folder(cls, folder=None, overrides=None):
        path = Path(folder or Path(__file__).parent) / "workbook_data.json"
        with path.open(encoding="utf-8") as handle:
            return cls(load(handle), overrides)

    def range(self, sheet, address):
        start, end, _, _ = area(address)
        return Values((self.cell(sheet, a) for a in coordinates(address)), end-start+1)

    def cell(self, sheet, address):
        address = address.replace("$", "")
        key = sheet, address
        if key in self.overrides:
            return self.overrides[key]
        if key in self.cache:
            return self.cache[key]
        data = self.sheets[sheet]
        formula = data["formulas"].get(address)
        if formula is None:
            v = data["inputs"].get(address)
            if isinstance(v, dict) and "error" in v:
                return FormulaError(v["error"])
            return v
        if key in self.active:
            raise RuntimeError(f"Circular dependency: {sheet}!{address}")
        self.active.add(key)
        try:
            _, expression = formula
            scope = {
                "__builtins__": {},
                "c": self.cell, "r": self.range, "s": sheet, "op": binary,
                "fn": function, "truth": truth, "FormulaError": FormulaError,
            }
            result = eval(compiled(expression), scope)
            if result is None:
                result = 0
        except FormulaFailure as err:
            result = err.value
        except Exception as err:
            raise RuntimeError(f"{sheet}!{address}: {formula[0]}") from err
        finally:
            self.active.remove(key)
        self.cache[key] = result
        return result

    def table(self, sheet, address, *, header=True, include_hidden=True, caption="", fill_headers=True):
        row0, row1, c0, c1 = area(address)
        hidden = set(self.sheets[sheet]["hidden_rows"])
        labels = [column_name(c) for c in range(c0, c1+1)]

        def vals(row):
            return [self.cell(sheet, f"{label}{row}") for label in labels]

        headings = vals(row0) if header else labels
        if header and fill_headers and sheet == "Thermodynamics Master Sheet" and address == "A3:L28":
            headings[-1] = self.cell(sheet, "L1")
        rows = [vals(r) for r in range(row0+int(header), row1+1) if include_hidden or r not in hidden]
        return Table(headings, rows, caption or f"{sheet.strip()} · {address}")

    def explain(self, sheet, address):
        expression = self.sheets[sheet]["formulas"].get(address)
        excel, python = expression if expression else ("Input", "—")
        return Table(["Cell", "Excel formula", "Translated Python", "Recalculated value"],
                     [[address, excel, python, self.cell(sheet, address)]])

    def plot(self, sheet, chart_number):
        return render_chart(self, self.sheets[sheet]["charts"][chart_number-1])


@dataclass
class SVG:
    content: str
    caption: str

    def _repr_svg_(self):
        return self.content

    def __repr__(self):
        return f"<Chart: {self.caption}>"


def render_chart(book, configuration):
    width, height = 740, 410
    xlo, xhi, ylo, yhi = 98, 712, 51, 291
    palette = ["#2563a6", "#c74424", "#258058", "#8846a1", "#945e19"]
    x_base, y_base = configuration.get("x_log_base"), configuration.get("y_log_base")
    series = []
    for item in configuration["series"]:
        def sequence(spec):
            if "ref" not in spec:
                return spec.get("values", [])
            sheet, address = spec["ref"]
            return book.range(sheet, address)
        pairs = list(zip(sequence(item["x"]), sequence(item["y"])))
        points = [(x,y) for x,y in pairs if is_number(x) and is_number(y) and isfinite(x) and isfinite(y)
                  and (not x_base or x > 0) and (not y_base or y > 0)]
        if points:
            series.append((item, points))
    def caption(x, y, label, size=13, anchor="middle", more=""):
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" {more}>{escape(label)}</text>'
    title = configuration["title"]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title,quote=True)}" style="background:white;color:#1b2634;font-family:Arial,sans-serif;fill:currentColor">', caption(width/2,27,title,16,more='font-weight="bold"')]
    if not series:
        return SVG("".join(parts+[caption(width/2,100,"No numerical chart points."),"</svg>"]),title)
    xx, yy = zip(*(p for _, pts in series for p in pts))
    def limits(v):
        lo,hi = min(v),max(v)
        margin=(hi-lo)*.05 if lo!=hi else max(abs(lo)*.05,.05)
        return lo-margin,hi+margin
    def transformed(v, base):
        return log(v, base) if base else v

    def axis_label(v, base):
        return f"{(base**v if base else v):.3g}"

    xmin,xmax=limits([transformed(v,x_base) for v in xx])
    ymin,ymax=limits([transformed(v,y_base) for v in yy])
    xp=lambda v: xlo+(transformed(v,x_base)-xmin)/(xmax-xmin)*(xhi-xlo)
    yp=lambda v: yhi-(transformed(v,y_base)-ymin)/(ymax-ymin)*(yhi-ylo)
    for i in range(6):
        x=xlo+i/5*(xhi-xlo); y=yhi-i/5*(yhi-ylo)
        parts.append(f'<path d="M{x} {ylo} V{yhi} M{xlo} {y} H{xhi}" fill="none" stroke="#dee5ec"/>')
        parts.append(caption(x,yhi+18,axis_label(xmin+i/5*(xmax-xmin),x_base),11))
        parts.append(caption(xlo-8,y+4,axis_label(ymin+i/5*(ymax-ymin),y_base),11,"end"))
    parts.extend([f'<path d="M{xlo} {ylo} V{yhi} H{xhi}" fill="none" stroke="#607080"/>',
                  caption((xlo+xhi)/2,yhi+40,configuration.get("x_label") or "X"),
                  caption(26,(ylo+yhi)/2,configuration.get("y_label") or "Y",more=f'transform="rotate(-90 26 {(ylo+yhi)/2})"')])
    for i,(item,points) in enumerate(series):
        color=palette[i%len(palette)]
        def line(pts, dash=""):
            line_data=" ".join(f"{xp(x):.2f},{yp(y):.2f}" for x,y in pts)
            return f'<polyline points="{line_data}" fill="none" stroke="{color}" stroke-width="1.7" {dash}/>'
        if item.get("line"):
            parts.append(line(points))
        if item.get("marker",True):
            parts.extend(f'<circle cx="{xp(x):.2f}" cy="{yp(y):.2f}" r="2.7" fill="{color}"/>' for x,y in points)
        if item.get("trendline")=="linear" and len({p[0] for p in points})>1:
            all_x, all_y=zip(*points)
            a,b,_=linear_regression(all_x,all_y)
            xs=min(all_x),max(all_x)
            parts.append(line([(x,a*x+b) for x in xs], 'stroke-dasharray="6 4"'))
        lx=114+(i%3)*204
        ly=356+(i//3)*18
        parts.append(f'<circle cx="{lx}" cy="{ly-4}" r="4" fill="{color}"/>')
        label=item["name"]
        if len(label)>28: label=label[:27]+"…"
        parts.append(caption(lx+11,ly,label,11,"start"))
    parts.append("</svg>")
    return SVG("".join(parts),title)


def display(*objects):
    """Show rich tables and SVG charts in Jupyter. Provide text output in Python."""
    try:
        from IPython.display import display as ipython_display
    except ImportError:
        print(*objects,sep="\n")
    else:
        ipython_display(*objects)

