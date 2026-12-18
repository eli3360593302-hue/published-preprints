"use strict";

// Exact integer replay for the five-qubit vertex lemma.
// Each pair [a,b] represents a+b*t, with t=1/sqrt(7).
const axes = "IXYZ";
const generators = ["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"];
const logical = ["IIIII", "XXXXX", "YYYYY", "ZZZZZ"];

function requireCheck(condition, message) {
    if (!condition) throw new Error(message);
}

function compose(left, right) {
    const pauli = [];
    let phase = left.phase;
    for (let site = 0; site < 5; site++) {
        const p = left.pauli[site];
        const q = axes.indexOf(right[site]);
        pauli.push(p ^ q);
        if (p !== q && p !== 0 && q !== 0) {
            phase += (p % 3 + 1 === q) ? 1 : 3;
        }
    }
    return {pauli, phase: phase % 4};
}

function signedTerms() {
    let stabilizers = [{pauli: [0, 0, 0, 0, 0], phase: 0}];
    for (const generator of generators) {
        stabilizers = stabilizers.concat(stabilizers.map(s => compose(s, generator)));
    }
    requireCheck(new Set(stabilizers.map(s => s.pauli.join(""))).size === 16,
        "Dependent stabilizer generators");
    return logical.map(axis => stabilizers.map(s => {
        const term = compose(s, axis);
        requireCheck(term.phase % 2 === 0, "Non-Hermitian Pauli product");
        return {pauli: term.pauli, sign: term.phase === 0 ? 1 : -1};
    }));
}

function fieldSign(a, b) {
    if (a === 0) return Math.sign(b);
    if (b === 0 || (a > 0) === (b > 0)) return Math.sign(a);
    return 7 * a * a > b * b ? Math.sign(a) : Math.sign(b);
}

function absolute(pair) {
    const sign = fieldSign(...pair);
    return [sign * pair[0], sign * pair[1]];
}

function inputVertices() {
    // Encode a signed monomial ±t^e as ±(e+1), with zero encoded as 0.
    const vertices = [];
    for (let axis = 1; axis <= 3; axis++) {
        for (const sign of [-1, 1]) {
            const vertex = [1, 0, 0, 0];
            vertex[axis] = sign;
            vertices.push(vertex);
        }
    }
    for (const x of [-2, 2]) {
        for (const y of [-2, 2]) {
            for (const z of [-2, 2]) vertices.push([1, x, y, z]);
        }
    }
    return vertices;
}

function termCoefficient(terms, input) {
    let a = 0;
    let b = 0;
    // (49*t^e) for e = 0,...,5 is (49,49*t,7,7*t,1,t).
    const magnitude = [49, 49, 7, 7, 1, 1];
    for (const term of terms) {
        let sign = term.sign;
        let power = 0;
        for (let site = 0; site < 5; site++) {
            const value = input[site][term.pauli[site]];
            sign *= Math.sign(value);
            power += Math.abs(value) - 1;
        }
        if (sign === 0) continue;
        const value = sign * magnitude[power];
        if (power % 2 === 0) a += value;
        else b += value;
    }
    return [a, b];
}

function weightPolynomial(terms) {
    const coefficients = Array(6).fill(0);
    for (const term of terms) {
        const weight = term.pauli.filter(p => p !== 0).length;
        coefficients[weight] += term.sign;
    }
    return coefficients;
}

const terms = signedTerms();
const homogeneous = terms.map(weightPolynomial);
requireCheck(JSON.stringify(homogeneous) === JSON.stringify([
    [1, 0, 0, 0, 15, 0], [0, 0, 0, -10, 0, 6],
    [0, 0, 0, -10, 0, 6], [0, 0, 0, -10, 0, 6],
]), "Unexpected homogeneous Pauli coset polynomials");

const vertices = inputVertices();
const summary = Array.from({length: 6}, (_, cubeInputs) => ({
    cubeInputs, total: 0, zero: 0, positive: 0, equality: 0,
}));
const count = vertices.length ** 5;
for (let cell = 0; cell < count; cell++) {
    let index = cell;
    let cubeInputs = 0;
    const input = [];
    for (let site = 0; site < 5; site++) {
        const vertex = index % vertices.length;
        index = (index - vertex) / vertices.length;
        input.push(vertices[vertex]);
        if (vertex >= 6) cubeInputs++;
    }
    const record = summary[cubeInputs];
    record.total++;
    const [denominator, ...numerators] = terms.map(group => termCoefficient(group, input));
    const denominatorSign = fieldSign(...denominator);
    requireCheck(denominatorSign >= 0, `Negative denominator at cell ${cell}`);
    if (denominatorSign === 0) {
        requireCheck(numerators.every(pair => fieldSign(...pair) === 0),
            `Nonzero numerator with zero denominator at cell ${cell}`);
        record.zero++;
        continue;
    }
    record.positive++;
    const absNumerators = numerators.map(absolute);
    const sumA = absNumerators.reduce((sum, pair) => sum + pair[0], 0);
    const sumB = absNumerators.reduce((sum, pair) => sum + pair[1], 0);
    let equality = false;
    for (const [a, b] of absNumerators) {
        // Check D - sum |N| + (1-k)|N_j| >= 0, with 1-k = 3-7*t.
        const slackSign = fieldSign(denominator[0] - sumA + 3 * a - b,
            denominator[1] - sumB + 3 * b - 7 * a);
        requireCheck(slackSign >= 0, `Violated facet at cell ${cell}`);
        equality ||= slackSign === 0;
    }
    if (equality) record.equality++;
}
console.log(JSON.stringify({total: count, homogeneous, summary}, null, 2));
