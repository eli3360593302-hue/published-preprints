"use strict";
const rows = [[1978, 19, 3], [1534, 24, 442], [1156, 830, 14]];
const guard = 1e-5;
const threshold = 189 / 200;

function check(condition, message) {
    if (!condition) {
        throw new Error(message);
    }
}

function logarithm(x) {
    check(x >= 2 ** -32 && x <= 2 ** 32, "log argument outside certified range");
    let exponent = 0;
    while (x < 1) { x *= 2; exponent -= 1; }
    while (x >= 2) { x *= 0.5; exponent += 1; }
    const t = (x - 1) / (x + 1);
    const square = t * t;
    let power = t;
    let sum = 0;
    for (let j = 0; j < 14; j += 1) {
        sum += power / (2 * j + 1);
        power *= square;
    }
    return 2 * sum + exponent * 0.6931471805599453;
}

function power99(x) {
    if (x < 1 / 16) { return 0; }
    const x2 = x * x;
    const x4 = x2 * x2;
    const x8 = x4 * x4;
    const x16 = x8 * x8;
    const x32 = x16 * x16;
    const x64 = x32 * x32;
    return ((x64 * x32) * x2) * x;
}

function logMoment(p, q) {
    const ratios = p.map((value, i) => value / q[i]);
    const largest = Math.max(...ratios);
    let scaled = 0;
    for (let i = 0; i < p.length; i += 1) {
        scaled += p[i] * power99(ratios[i] / largest);
    }
    return 99 * logarithm(largest) + logarithm(scaled);
}

function bothMoments(p, q) {
    return [logMoment(p, q), logMoment(q, p)];
}

function positiveWeight(moments) {
    return (189 * moments[0] + 11 * moments[1]) / 200;
}

function inputMoments(p, q) {
    if (p === q) { return [0, 0]; }
    if (q === 0 || p === 1) { return [Infinity, Infinity]; }
    return bothMoments([p, 1 - p], [q, 1 - q]);
}

function outputRow(p, a, b) {
    return a.map((component, i) => (p * component + (1 - p) * b[i]) / 2000);
}

function verifyOrientation(first, second) {
    const a = rows[first];
    const b = rows[second];
    const boxes = [[0, 1, 0, 1, 0]];
    const stats = { nodes: 0, outside: 0, tails: 0, erasure: 0, corners: 0, splits: 0, maxDepth: 0 };
    let minCornerGap = Infinity;
    while (boxes.length > 0) {
        const [pLow, pHigh, qLow, qHigh, depth] = boxes.pop();
        stats.nodes += 1;
        stats.maxDepth = Math.max(stats.maxDepth, depth);
        check(depth <= 60, "unresolved box at the depth limit");
        if (pHigh <= qLow) { stats.outside += 1; continue; }
        if (1e6 * pHigh <= 1 || 1e6 * (1 - qLow) <= 1) { stats.tails += 1; continue; }
        if (Math.max(...inputMoments(pHigh, qLow)) <= 14 - guard) {
            stats.erasure += 1;
            continue;
        }
        if (pLow > qHigh) {
            const lower = positiveWeight(inputMoments(pLow, qHigh));
            const upper = positiveWeight(bothMoments(outputRow(pHigh, a, b), outputRow(qLow, a, b)));
            const gap = threshold * lower - upper;
            if (gap >= guard) {
                stats.corners += 1;
                minCornerGap = Math.min(minCornerGap, gap);
                continue;
            }
        }
        stats.splits += 1;
        if (pHigh - pLow >= qHigh - qLow) {
            const center = (pLow + pHigh) / 2;
            boxes.push([pLow, center, qLow, qHigh, depth + 1], [center, pHigh, qLow, qHigh, depth + 1]);
        } else {
            const center = (qLow + qHigh) / 2;
            boxes.push([pLow, pHigh, qLow, center, depth + 1], [pLow, pHigh, center, qHigh, depth + 1]);
        }
    }
    check(stats.nodes === 2 * stats.splits + 1, "invalid tree count");
    check(stats.nodes === stats.outside + stats.tails + stats.erasure + stats.corners + stats.splits,
        "incomplete node accounting");
    return { first, second, ...stats, minCornerGap };
}

function verify() {
    for (const row of rows) {
        check(row.every(x => x >= 3) && row.reduce((x, y) => x + y, 0) === 2000, "row check");
    }
    const binary = [];
    for (let first = 0; first < rows.length; first += 1) {
        for (let second = 0; second < rows.length; second += 1) {
            if (first !== second) {
                const variationNumerator = rows[first].reduce((sum, x, i) => sum + Math.abs(x - rows[second][i]), 0);
                check(variationNumerator <= 1680, "erasure bound");
                binary.push(verifyOrientation(first, second));
            }
        }
    }
    const p = 688 / 1000;
    const q = 206 / 1000;
    const shared = rows[0].map((x, i) => (82 * x + 18 * rows[2][i]) / 100);
    const inputValue = positiveWeight(inputMoments(p, q));
    const outputValue = positiveWeight(bothMoments(outputRow(p, rows[1], shared), outputRow(q, rows[1], shared)));
    const witnessGap = outputValue - threshold * inputValue;
    check(witnessGap >= guard, "ternary witness gap unresolved");
    return { order: 100, lambda: "189/200", binaryUpperBound: "189/200", binary, inputValue, outputValue, witnessGap };
}

console.log(JSON.stringify(verify(), null, 2));
