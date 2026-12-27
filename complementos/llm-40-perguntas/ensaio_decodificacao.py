"""Ensaio didático, sem modelo, rede ou biblioteca externa."""
import math, random
from collections import Counter
P = {"inspecionar": .50, "registrar": .25, "aguardar": .15, "encerrar": .10}
def norm(p):
    total = sum(p.values())
    return {k: v/total for k, v in p.items()}
def temperature(p, t):
    if t <= 0: raise ValueError("temperatura deve ser positiva")
    return norm({k: v**(1/t) for k,v in p.items()})
def ranked(p): return sorted(p, key=lambda k: (-p[k], k))
def top_k(p, k): return norm({x:p[x] for x in ranked(p)[:k]})
def top_p(p, threshold):
    keep = {}
    for x in ranked(p):
        keep[x] = p[x]
        if sum(keep.values()) >= threshold: break
    return norm(keep)
def min_p(p, threshold):
    return norm({x:v for x,v in p.items() if v >= threshold*max(p.values())})
def sample(p, seed=314, n=10000):
    rng = random.Random(seed)
    return Counter(rng.choices(list(p), weights=list(p.values()), k=n))
if __name__ == "__main__":
    assert ranked(P)[0] == "inspecionar"
    assert set(top_k(P,2)) == {"inspecionar","registrar"}
    assert set(top_p(P,.80)) == {"inspecionar","registrar","aguardar"}
    assert set(min_p(P,.40)) == {"inspecionar","registrar"}
    assert temperature(P,.5)["inspecionar"] > P["inspecionar"] > temperature(P,1.5)["inspecionar"]
    for name,p in [("base",P),("T=.5",temperature(P,.5)),("T=1.5",temperature(P,1.5)),("top-k=2",top_k(P,2)),("top-p=.80",top_p(P,.80)),("min-p=.40",min_p(P,.40))]:
        assert math.isclose(sum(p.values()),1)
        counts=sample(p)
        assert set(counts) <= set(p)
        assert counts == sample(p)
        assert all(abs(counts[k]/10000-v)<.025 for k,v in p.items())
        print(name, {k:round(v,4) for k,v in p.items()}, dict(sorted(counts.items())))
    print("PASS: 6 distribuições, suporte, normalização, repetibilidade e frequência.")
