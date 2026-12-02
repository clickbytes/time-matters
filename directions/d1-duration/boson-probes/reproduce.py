"""Compare bound-ring probes at common velocities, using the frozen size criteria."""
import argparse
import csv
import os
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"  # Small momentum blocks run serially.
import numpy as np
from hrcm.boson_probes import ground_point

ROOT = Path(__file__).parent
SIZES = (12, 18, 24)
NUMBERS = (1, 2, 3, 4)
STRENGTHS = (1, 2, 4)
FRACTIONS = (.25, .5, .75)


def folded(m, L):
    return min(m % L, (-m) % L)


def bands():
    states = {}
    for L in SIZES:
        for U in STRENGTHS:
            for n in NUMBERS:
                for m in range(L//2 + 1):
                    p = ground_point(L,n,U,m)
                    K = 2*np.pi*m/L
                    ref = -2*np.cos(K) if n==1 else (
                        -np.hypot(U,4*np.cos(K/2)) if n==2 else None)
                    threshold = min((states[L,U,r,folded(q,L)]["E"] +
                                     states[L,U,n-r,folded(m-q,L)]["E"]
                                     for r in range(1,n//2+1) for q in range(L)), default=None)
                    states[L,U,n,m] = dict(L=L,n=n,U=U,m=m,K=K,E=p.energy,cos1=p.cos1,
                        cos2=p.cos2,velocity=p.velocity,residual=p.residual,
                        threshold=threshold,margin=threshold-p.energy if n>1 else None,
                        reference_energy=ref,reference_error=abs(p.energy-ref) if ref is not None else None)
    return states


def ascending(states,L,U,n):
    branch = [states[L,U,n,0]]
    for m in range(1,L//2+1):
        p = states[L,U,n,m]
        if p["velocity"] <= branch[-1]["velocity"]:
            break
        branch.append(p)
    return branch


def interpolate(branch, v):
    speeds = [p["velocity"] for p in branch]
    i = np.searchsorted(speeds, v)
    low, high = branch[i-1:i+1]
    weight = (v-speeds[i-1]) / (speeds[i]-speeds[i-1])
    ratios = [(low[key]*(1-weight)+high[key]*weight)/branch[0][key]
              for key in ("cos1","cos2")]
    margin = min(low["margin"], high["margin"]) if low["n"]>1 else None
    return dict(m_low=low["m"], m_high=high["m"],weight=weight,
                rate1=ratios[0],rate2=ratios[1],motion1=abs(ratios[0]-1),
                motion2=abs(ratios[1]-1),gap=abs(ratios[0]-ratios[1]),margin=margin)


def assess(states):
    values, convergence, trends = [], [], []
    for U in STRENGTHS:
        branches = {(L,n):ascending(states,L,U,n) for L in SIZES for n in NUMBERS}
        cap = min(branch[-1]["velocity"] for branch in branches.values())
        if cap <= 1e-10:
            raise ArithmeticError("No common positive velocity")
        for fraction in FRACTIONS:
            decisions = []
            for n in NUMBERS:
                sequence = []
                for L in SIZES:
                    branch = branches[L,n]
                    row = dict(U=U,fraction=fraction,velocity=fraction*cap,cap=cap,L=L,n=n,
                               branch_end=branch[-1]["m"],**interpolate(branch,fraction*cap))
                    sequence.append(row)
                    values.append(row)
                fine = sequence[-1]
                err = {}
                reasons = []
                for key in ("motion1","motion2","gap","margin"):
                    vals = [r[key] for r in sequence]
                    err[key+"_error"] = None if vals[0] is None else max(
                        abs(vals[1]-vals[0]),abs(vals[2]-vals[1]),1e-8)
                for key in ("motion1","motion2"):
                    if fine[key] <= err[key+"_error"]:
                        reasons.append(key+"_unresolved")
                if n>1 and (min(row["margin"] for row in sequence)<=0 or
                            fine["margin"]<=err["margin_error"]):
                    reasons.append("binding_unresolved")
                result = dict(**fine,**err,eligible=not reasons,reasons="|".join(reasons))
                convergence.append(result)
                decisions.append(result)
            changes = []
            for left,right in zip(decisions, decisions[1:]):
                delta = right["gap"]-left["gap"]
                error = left["gap_error"]+right["gap_error"]
                if not (left["eligible"] and right["eligible"]):
                    status = "ineligible"
                elif delta>error:
                    status = "increase"
                elif delta < -error:
                    status = "decrease"
                else:
                    status = "unresolved"
                changes.append(status)
            status = "counterexample" if "increase" in changes else (
                "decreasing" if all(c=="decrease" for c in changes) else "unresolved")
            trends.append(dict(U=U,fraction=fraction,velocity=fraction*cap,cap=cap,
                               one_two=changes[0],two_three=changes[1],three_four=changes[2],
                               status=status))
    return values,convergence,trends


def write_csv(path, rows):
    rows = list(rows)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.12g}" if isinstance(v,float) else v for k,v in row.items()})


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    states = bands()
    values,errors,trends = assess(states)
    for name,rows in (("bands",states.values()),("responses",values),("convergence",errors),
                      ("decisions",trends)):
        write_csv(out / (name+".csv"),rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT)
    main(parser.parse_args().out)
