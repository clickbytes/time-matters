"""Generate and score blinded persistent-marker histories in the frozen design."""
import argparse
import csv
from pathlib import Path

import numpy as np

from hrcm.trace_clocks import simulate_pairs
from reader import read

ROOT = Path(__file__).parent
HISTORIES = 10_000
SEED = 20261202
SCHEDULES = {"low":(1,1),"high":(2,2),"rising":(1,2),"falling":(2,1)}


def score(markers, duration, name, histories=HISTORIES):
    index = tuple(SCHEDULES).index(name)
    rng = np.random.default_rng(np.random.SeedSequence([SEED,markers,duration,index]))
    schedule = [(duration/2, level) for level in SCHEDULES[name]]
    first, second, swapped = simulate_pairs(rng, markers, histories, schedule)
    result = read(first,second,markers)
    sat = result["saturated"]
    estimates = result["estimates"]
    error = estimates[np.isfinite(estimates)] - duration
    covered = (result["lower"] <= duration) & (duration <= result["upper"])
    row = dict(markers=markers,duration=duration,schedule=name,histories=histories,
               finite=len(error),bias=error.mean(),mae=abs(error).mean(),
               rmse=np.sqrt(np.mean(error**2)),coverage=covered.mean(),
               saturated_one=sat[:,0].mean(),saturated_two=sat[:,1].mean(),
               saturated_any=np.any(sat,axis=1).mean(),
               empty_intervals=np.sum(result["upper"]<result["lower"]))
    chronological = np.where(swapped,-1,1)
    for channel in ("one","both"):
        order = result["order_"+channel]
        row.update({channel+"_correct":np.sum(order==chronological),
                    channel+"_wrong":np.sum(order==-chronological),
                    channel+"_ties":np.sum(order==0)})
    return row


def pause_control(markers):
    args = (markers,HISTORIES)
    def draw(schedule):
        rng = np.random.default_rng(np.random.SeedSequence([SEED,markers,999]))
        return simulate_pairs(rng,*args,schedule)
    short = draw(((8,1),(8,2)))
    paused = draw(((8,1),(12,0),(8,2)))
    same = all(np.array_equal(a,b) for a,b in zip(short,paused))
    blinded = read(*paused[:2],markers,silent_intervals=True)
    unknown = np.isnan(blinded["estimates"]) & np.isposinf(blinded["upper"])
    return dict(markers=markers,histories=HISTORIES,active_duration=16,
                external_without_pause=16,external_with_pause=28,
                identical_snapshot_pairs=same,unknown_duration_count=int(unknown.sum()))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.12g}" if isinstance(v,float) else v for k,v in row.items()})


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    rows = [score(m,t,name) for m in (64,256) for t in (4,8,16,32,48) for name in SCHEDULES]
    write_csv(out / "results.csv",rows)
    write_csv(out / "pause-control.csv",[pause_control(m) for m in (64,256)])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT)
    main(parser.parse_args().out)
