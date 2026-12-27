"""Rainfall statistics analyzer."""
import statistics

def analyze(daily_mm):
    wet=[d for d in daily_mm if d>=1.0]
    # longest dry/wet spells
    def longest(pred):
        best=cur=0
        for d in daily_mm:
            cur=cur+1 if pred(d) else 0
            best=max(best,cur)
        return best
    sorted_d=sorted(daily_mm)
    def pct(p): return sorted_d[min(len(sorted_d)-1,int(p/100*len(sorted_d)))]
    # linear trend slope mm/day
    n=len(daily_mm); xs=list(range(n)); mx=statistics.mean(xs); my=statistics.mean(daily_mm)
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,daily_mm))/sum((x-mx)**2 for x in xs)
    return {"total_mm":round(sum(daily_mm),1),"mean_mm":round(my,2),
            "wet_days":len(wet),"dry_days":n-len(wet),"max_mm":max(daily_mm),
            "longest_dry_spell":longest(lambda d:d<1),"longest_wet_spell":longest(lambda d:d>=1),
            "p50":pct(50),"p90":pct(90),"p99":pct(99),"trend_mm_per_day":round(slope,4),
            "heavy_days_gt_50mm":sum(1 for d in daily_mm if d>50)}

if __name__=="__main__":
    data=[0,0,5.2,12.4,0,0,0,45.0,78.3,22.1,3.0,0,0,8.8,15.6,0,62.0,10.2,0,0,1.5,4.4,0,0,0,33.3,18.9,6.7,0,2.2]
    for k,v in analyze(data).items(): print(f"{k}: {v}")
