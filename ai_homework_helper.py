#!/usr/bin/env python3
"""AI Homework Helper - step-by-step help for maths, science and grammar.
Stdlib only; every solver shows its working, not just the answer."""
import math
import re
from fractions import Fraction

SCIENCE_FACTS = {
    "photosynthesis": "Plants convert sunlight, water and CO2 into glucose and oxygen: 6CO2 + 6H2O -> C6H12O6 + 6O2.",
    "gravity": "Gravity pulls objects together. On Earth, acceleration due to gravity is about 9.8 m/s^2.",
    "water cycle": "Evaporation -> condensation -> precipitation -> collection, driven by the Sun.",
    "atom": "An atom has protons and neutrons in the nucleus, with electrons orbiting around it.",
    "force": "Newton's second law: Force = mass x acceleration (F = ma).",
    "cell": "The cell is the basic unit of life; mitochondria produce energy (ATP).",
}
GRAMMAR_TIPS = {
    "tense": "Use past tense for finished actions ('I went'), present for habits ('I go daily').",
    "article": "Use 'a' before consonant sounds, 'an' before vowel sounds, 'the' for specific things.",
    "plural": "Most nouns add -s; words ending in s/x/ch/sh add -es (box -> boxes).",
    "comma": "Use commas to separate list items and after introductory phrases.",
}


def solve_arithmetic(expr):
    """Safely evaluate + - * / % ** and parentheses, showing the result."""
    if not re.fullmatch(r"[0-9+\-*/().% ]+", expr or ""):
        return [f"Sorry, '{expr}' contains unsupported characters."]
    try:
        result = eval(expr, {"__builtins__": {}}, {})  # sanitised above
    except ZeroDivisionError:
        return ["Step 1: Division by zero is undefined - check the expression."]
    except Exception as exc:
        return [f"Could not solve '{expr}': {exc}"]
    return [f"Step 1: Apply BODMAS - brackets, orders, division/multiplication, addition/subtraction.",
            f"Step 2: {expr} = {result}"]


def solve_linear(a, b, c):
    """Solve a*x + b = c step by step."""
    if a == 0:
        return ["Coefficient of x is 0, so this is not a linear equation in x."]
    x = Fraction(c - b, a)
    return [f"Equation: {a}x + {b} = {c}",
            f"Step 1: Subtract {b} from both sides -> {a}x = {c - b}",
            f"Step 2: Divide both sides by {a} -> x = {x} ({float(x):g})"]


def solve_quadratic(a, b, c):
    if a == 0:
        return solve_linear(b, c, 0)
    disc = b * b - 4 * a * c
    steps = [f"Equation: {a}x^2 + {b}x + {c} = 0",
             f"Step 1: Discriminant D = b^2 - 4ac = {disc}"]
    if disc < 0:
        steps.append("Step 2: D < 0, so there are no real roots.")
    else:
        r1 = (-b + math.sqrt(disc)) / (2 * a)
        r2 = (-b - math.sqrt(disc)) / (2 * a)
        steps.append(f"Step 2: x = (-b +/- sqrt(D)) / 2a -> x = {r1:g} or x = {r2:g}")
    return steps


def geometry(shape, **kw):
    try:
        if shape == "circle":
            r = kw["radius"]
            return [f"Area = pi*r^2 = {math.pi * r * r:.2f}",
                    f"Circumference = 2*pi*r = {2 * math.pi * r:.2f}"]
        if shape == "triangle":
            b, h = kw["base"], kw["height"]
            return [f"Area = (1/2)*base*height = {0.5 * b * h:g}"]
        if shape == "rectangle":
            l, w = kw["length"], kw["width"]
            return [f"Area = length*width = {l * w:g}",
                    f"Perimeter = 2*(length+width) = {2 * (l + w):g}"]
        if shape == "pythagoras":
            a, b = kw["a"], kw["b"]
            return [f"Hypotenuse = sqrt({a}^2 + {b}^2) = {math.hypot(a, b):g}"]
    except KeyError as exc:
        return [f"Missing value {exc} for shape '{shape}'."]
    return [f"Unknown shape '{shape}'. Try circle, triangle, rectangle, pythagoras."]


def help_with(subject, topic):
    subject, topic = subject.lower(), topic.lower()
    if subject == "science":
        for key, fact in SCIENCE_FACTS.items():
            if key in topic:
                return [fact]
        return [f"No fact card for '{topic}' yet. Available: {', '.join(SCIENCE_FACTS)}"]
    if subject in ("english", "grammar"):
        for key, tip in GRAMMAR_TIPS.items():
            if key in topic:
                return [tip]
        return [f"No tip for '{topic}' yet. Available: {', '.join(GRAMMAR_TIPS)}"]
    return [f"Subject '{subject}' not covered. Try maths, science or grammar."]


def show(title, lines):
    print(f"\n--- {title} ---")
    for line in lines:
        print(" ", line)


if __name__ == "__main__":
    print("=" * 56); print("AI HOMEWORK HELPER - demo"); print("=" * 56)
    show("Arithmetic: 12 + 8 * 3", solve_arithmetic("12 + 8 * 3"))
    show("Arithmetic: (45 - 5) / 8", solve_arithmetic("(45 - 5) / 8"))
    show("Algebra: 3x + 5 = 20", solve_linear(3, 5, 20))
    show("Quadratic: x^2 - 5x + 6 = 0", solve_quadratic(1, -5, 6))
    show("Geometry: circle r=7", geometry("circle", radius=7))
    show("Geometry: pythagoras 3-4", geometry("pythagoras", a=3, b=4))
    show("Science: photosynthesis", help_with("science", "photosynthesis"))
    show("Grammar: articles", help_with("grammar", "article"))
    show("Edge case: 10 / 0", solve_arithmetic("10 / 0"))
