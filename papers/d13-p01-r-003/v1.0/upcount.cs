using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Linq;
using System.Numerics;

struct Literal
{
    public readonly int Variable;
    public readonly bool Sign;
    public Literal(int variable, bool sign) { Variable = variable; Sign = sign; }
}

struct Arc
{
    public int Variable, From, To, Complement;
}

sealed class Instance
{
    public readonly int Width, Cap, Variables, Nodes;
    public readonly Literal[][] Rows;
    public readonly int[] Targets;
    public readonly Literal[][] Incidence;
    public readonly Arc[] Arcs;
    public readonly int[] ComplementNode;
    public readonly int[] ForcedZero;

    private int Var(int phase, int value) { return (phase % (Width - 1)) * Cap + value; }
    private int Node(int phase, int value) { return phase == 0 ? value : Cap + (phase - 1) * Cap / 2 + value; }

    public Instance(int width)
    {
        Width = width;
        Cap = 1 << (Width - 1);
        Variables = (Width - 1) * Cap;
        Nodes = Cap + (Width - 1) * Cap / 2;
        var rows = new List<Literal[]>();
        var targets = new List<int>();
        var forcedZero = new List<int>();
        for (int word = 0; word < 2 * Cap; ++word)
        {
            var terms = new List<int>();
            for (int phase = 0; phase < Width; ++phase)
            {
                int value = (word & ((1 << phase) - 1)) | ((word >> (phase + 1)) << phase);
                terms.Add(Var(phase, value));
            }
            var row = new List<Literal>();
            foreach (var same in terms.GroupBy(x => x))
            {
                if (same.Count() > 1) forcedZero.Add(same.Key);
                else row.Add(new Literal(same.Key, true));
            }
            rows.Add(row.ToArray());
            targets.Add(1);
        }
        for (int phase = 0; phase < Width - 1; ++phase)
        {
            for (int value = 0; value < Cap / 2; ++value)
            {
                rows.Add(new[] {
                    new Literal(Var(phase, value), true),
                    new Literal(Var(phase, value + Cap / 2), true),
                    new Literal(Var(phase + 1, 2 * value), false),
                    new Literal(Var(phase + 1, 2 * value + 1), false),
                });
                targets.Add(2);
            }
        }
        for (int phase = 0; phase < Width - 1; ++phase)
        {
            int selectedPhase = phase;
            rows.Add(Enumerable.Range(0, Cap).Select(x => new Literal(Var(selectedPhase, x), true)).ToArray());
            targets.Add(Cap / Width);
        }
        Rows = rows.ToArray();
        Targets = targets.ToArray();
        ForcedZero = forcedZero.ToArray();
        var watchers = Enumerable.Range(0, Variables).Select(_ => new List<Literal>()).ToArray();
        for (int r = 0; r < Rows.Length; ++r)
            foreach (Literal entry in Rows[r]) watchers[entry.Variable].Add(new Literal(r, entry.Sign));
        Incidence = watchers.Select(x => x.ToArray()).ToArray();

        Arcs = new Arc[Width * Cap];
        ComplementNode = new int[Nodes];
        for (int phase = 0; phase < Width; ++phase)
        {
            for (int value = 0; value < Cap; ++value)
            {
                Arcs[phase * Cap + value] = new Arc {
                    Variable = Var(phase, value),
                    From = Node(phase, phase == 0 ? value : value / 2),
                    To = Node((phase + 1) % Width, phase + 1 == Width ? value : value % (Cap / 2)),
                    Complement = phase * Cap + (value ^ (Cap - 1))
                };
            }
            int part = phase == 0 ? Cap : Cap / 2;
            for (int value = 0; value < part; ++value)
                ComplementNode[Node(phase, value)] = Node(phase, value ^ (part - 1));
        }
    }
}

sealed class Search
{
    private readonly Instance graph;
    private readonly sbyte[] values;
    private readonly int[] left, need, trail, union;
    private readonly int[] degree, adj0, adj1;
    private readonly Stopwatch elapsed = Stopwatch.StartNew();
    private readonly long maxVisits, pruneEvery;
    private readonly List<int> selected = new List<int>();
    private int trailSize;
    private long visited, models, connected, symmetricModels, symmetricPositive;
    private BigInteger tours, symmetricTours;
    private ulong hashSum, hashXor;

    public Search(Instance graph, long maxVisits, long pruneEvery)
    {
        this.graph = graph;
        this.maxVisits = maxVisits;
        this.pruneEvery = pruneEvery;
        values = new sbyte[graph.Variables];
        for (int i = 0; i < values.Length; ++i) values[i] = -1;
        left = graph.Rows.Select(r => r.Length).ToArray();
        need = (int[])graph.Targets.Clone();
        trail = new int[graph.Variables];
        union = new int[graph.Nodes];
        degree = new int[graph.Nodes];
        adj0 = new int[graph.Nodes];
        adj1 = new int[graph.Nodes];
    }

    private bool Assign(int variable, sbyte bit)
    {
        if (values[variable] >= 0) return values[variable] == bit;
        values[variable] = bit;
        trail[trailSize++] = variable;
        foreach (Literal entry in graph.Incidence[variable])
        {
            --left[entry.Variable];
            if ((bit == 1) == entry.Sign) --need[entry.Variable];
        }
        return true;
    }

    private bool Propagate(int pointer)
    {
        while (pointer < trailSize)
        {
            int variable = trail[pointer++];
            foreach (Literal entry in graph.Incidence[variable])
            {
                int row = entry.Variable;
                int remaining = left[row];
                int required = need[row];
                if (required < 0 || required > remaining) return false;
                if (remaining == 0 || (required != 0 && required != remaining)) continue;
                foreach (Literal term in graph.Rows[row])
                    if (values[term.Variable] < 0) Assign(term.Variable, (sbyte)(((required == remaining) == term.Sign) ? 1 : 0));
            }
        }
        return true;
    }

    private void Undo(int top)
    {
        while (trailSize > top)
        {
            int variable = trail[--trailSize];
            sbyte bit = values[variable];
            values[variable] = -1;
            foreach (Literal entry in graph.Incidence[variable])
            {
                ++left[entry.Variable];
                if ((bit == 1) == entry.Sign) ++need[entry.Variable];
            }
        }
    }

    public bool Root(int phase, int[] extra)
    {
        foreach (int variable in graph.ForcedZero) Assign(variable, 0);
        if (!Assign(phase * graph.Cap, 1)) return false;
        foreach (int variable in extra) if (!Assign(variable, 1)) return false;
        return Propagate(0);
    }

    private int BranchRow()
    {
        int bestRow = -1, bestSize = int.MaxValue, bestPriority = 0;
        for (int r = 0; r < 2 * graph.Cap; ++r)
        {
            if (need[r] != 1 || left[r] > bestSize) continue;
            if (left[r] < 2) throw new InvalidOperationException("Unpropagated coverage row");
            int priority = 0;
            foreach (Literal term in graph.Rows[r])
                if (values[term.Variable] < 0) priority += graph.Incidence[term.Variable].Length;
            if (left[r] < bestSize || priority > bestPriority)
            {
                bestRow = r;
                bestSize = left[r];
                bestPriority = priority;
            }
        }
        return bestRow;
    }

    public bool Enumerate()
    {
        ++visited;
        if (visited > maxVisits) return false;
        if (visited % 1000000 == 0) Report("PROGRESS");
        if (pruneEvery > 0 && visited % pruneEvery == 0 && !CanConnect()) return true;
        int r = BranchRow();
        if (r < 0)
        {
            if (trailSize != graph.Variables) throw new InvalidOperationException("Unassigned variable at a leaf");
            Accept();
            return true;
        }
        int old = trailSize;
        foreach (Literal term in graph.Rows[r])
        {
            if (values[term.Variable] >= 0) continue;
            Assign(term.Variable, 1);
            bool finished = !Propagate(old) || Enumerate();
            Undo(old);
            if (!finished) return false;
        }
        return true;
    }

    public void Split(int depth)
    {
        int r = depth == 0 ? -1 : BranchRow();
        if (r < 0)
        {
            Console.WriteLine("TASK " + string.Join(" ", selected));
            return;
        }
        int old = trailSize;
        foreach (Literal term in graph.Rows[r])
        {
            if (values[term.Variable] >= 0) continue;
            Assign(term.Variable, 1);
            if (Propagate(old))
            {
                selected.Add(term.Variable);
                Split(depth - 1);
                selected.RemoveAt(selected.Count - 1);
            }
            Undo(old);
        }
    }

    public void Report(string label)
    {
        Console.WriteLine("{0} visits={1} models={2} connected={3} symmetric={4} symmetric_positive={5} tours={6} symmetric_tours={7} hash={8:x16}:{9:x16} time={10:F3}",
            label, visited, models, connected, symmetricModels, symmetricPositive, tours, symmetricTours, hashSum, hashXor, elapsed.Elapsed.TotalSeconds);
    }

    private void UnionReset()
    {
        for (int i = 0; i < union.Length; ++i) union[i] = i;
    }

    private int Find(int node)
    {
        while (union[node] != node)
        {
            union[node] = union[union[node]];
            node = union[node];
        }
        return node;
    }

    private bool CanConnect()
    {
        UnionReset();
        foreach (Arc arc in graph.Arcs)
            if (values[arc.Variable] != 0) union[Find(arc.From)] = Find(arc.To);
        int component = -1;
        foreach (Arc arc in graph.Arcs)
        {
            if (values[arc.Variable] != 1) continue;
            int current = Find(arc.From);
            if (component >= 0 && current != component) return false;
            component = current;
        }
        return true;
    }

    private void AddArc(int from, int to)
    {
        int d = degree[from]++;
        if (d == 0) adj0[from] = to;
        else if (d == 1) adj1[from] = to;
        else throw new InvalidOperationException("Degree greater than two");
    }

    private void Accept()
    {
        ++models;
        UnionReset();
        Array.Clear(degree, 0, degree.Length);
        int first = -1;
        bool invariant = true;
        foreach (Arc arc in graph.Arcs)
        {
            if (values[arc.Variable] != 1) continue;
            AddArc(arc.From, arc.To);
            first = arc.From;
            union[Find(arc.From)] = Find(arc.To);
            if (values[graph.Arcs[arc.Complement].Variable] != 1) invariant = false;
        }
        int component = Find(first);
        for (int i = 0; i < graph.Nodes; ++i)
            if (degree[i] > 0 && Find(i) != component) return;
        ++connected;
        BigInteger ordinary = Circuits();
        BigInteger fixedClasses = BigInteger.Zero;

        if (invariant)
        {
            ++symmetricModels;
            bool voltage = false;
            Array.Clear(degree, 0, degree.Length);
            foreach (Arc arc in graph.Arcs)
            {
                if (values[arc.Variable] != 1 || arc.From > graph.ComplementNode[arc.From]) continue;
                AddArc(arc.From, Math.Min(arc.To, graph.ComplementNode[arc.To]));
                voltage ^= arc.To > graph.ComplementNode[arc.To];
            }
            if (voltage)
            {
                ++symmetricPositive;
                fixedClasses = Circuits();
            }
        }
        tours += ordinary;
        symmetricTours += fixedClasses;
        ulong hash = 0xcbf29ce484222325UL;
        for (int i = 0; i < values.Length; ++i)
            if (values[i] == 1) hash = unchecked((hash ^ (ulong)i) * 0x100000001b3UL);
        hashSum = unchecked(hashSum + hash);
        int shift = (int)((ordinary+fixedClasses) & 63);
        hashXor ^= (hash << shift) | (hash >> ((64 - shift) & 63));
    }

    private BigInteger Circuits()
    {
        var branching = new List<int>();
        var labels = new int[graph.Nodes];
        for (int i = 0; i < degree.Length; ++i)
            if (degree[i] == 2)
            {
                labels[i] = branching.Count;
                branching.Add(i);
            }
        if (branching.Count <= 1) return BigInteger.One;
        int dim = branching.Count - 1;
        var matrix = new BigInteger[dim * dim];
        for (int i = 0; i < dim; ++i)
        {
            int v = branching[i];
            matrix[i * dim + i] = 2;
            for (int k = 0; k < 2; ++k)
            {
                int q = k == 0 ? adj0[v] : adj1[v];
                while (degree[q] == 1) q = adj0[q];
                if (degree[q] != 2) throw new InvalidOperationException("Missing successor");
                int j = labels[q];
                if (j < dim) --matrix[i * dim + j];
            }
        }
        BigInteger prior = BigInteger.One;
        for (int k = 0; k + 1 < dim; ++k)
        {
            BigInteger pivot = matrix[k * dim + k];
            if (pivot <= 0) throw new InvalidOperationException("Nonpositive leading arborescence minor");
            for (int i = k + 1; i < dim; ++i)
            {
                BigInteger factor = matrix[i * dim + k];
                for (int j = k + 1; j < dim; ++j)
                {
                    BigInteger difference = matrix[i * dim + j] * pivot - factor * matrix[k * dim + j];
                    BigInteger remainder;
                    matrix[i * dim + j] = BigInteger.DivRem(difference, prior, out remainder);
                    if (!remainder.IsZero) throw new InvalidOperationException("Inexact Bareiss division");
                }
            }
            prior = pivot;
        }
        BigInteger answer = matrix[dim * dim - 1];
        if (answer <= 0) throw new InvalidOperationException("Nonpositive arborescence count");
        return answer;
    }
}

static class Program
{
    public static void Main(string[] args)
    {
        int width = int.Parse(args[0]), phase = int.Parse(args[1]);
        if ((width != 4 && width != 8) || phase <= 0 || phase >= width-1)
            throw new ArgumentException("Use width 4 or 8 and an interior position of the diamond");
        bool split = args.Length > 4 && args[4] == "--split";
        int[] extra = split ? new int[0] : args.Skip(4).Select(int.Parse).ToArray();
        Console.WriteLine("width={0} phase={1} assigned={2}", width, phase, string.Join(",", extra));
        var search = new Search(new Instance(width), long.Parse(args[2]), long.Parse(args[3]));
        bool ready = search.Root(phase, extra);
        if (split && ready) search.Split(int.Parse(args[5]));
        else search.Report(!ready || search.Enumerate() ? "EXHAUSTED" : "CUTOFF");
    }
}
