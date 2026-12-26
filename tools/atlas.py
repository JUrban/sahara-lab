"""Station comparisons in chapters 49–50. Independent transcriptions of public station facts.

Each monthly series refers to a station in JMA's ClimatView display. Aggregates
are editorial calculations. No missing month is imputed, no surface interpolated.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from math import isclose
from html import escape as esc
import json

from economics import save_csv
from manuscript import ASSETS, DOCS, ROOT, TEMPLATES

REGISTER=json.loads((ROOT/"data/stations.json").read_text(encoding="utf-8"))
SOURCE="Sahara Lab calculations based on JMA ClimatView monthly normals, 1991–2020 base period"
MONTHS="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def tenths(seq):
    values=[round(v*10) for v in seq]
    assert len(values)==12 and all(isclose(x,y/10) for x,y in zip(seq, values))
    return values


def quarters(seq):
    return [sum((seq+seq)[i:i+3]) for i in range(12)]


def label(q):
    return MONTHS[q]+"–"+MONTHS[(q+2)%12]


@dataclass
class Point:
    raw: dict

    def __post_init__(self):
        r=self.raw
        self.id=r["id"]
        self.review=r.get("review","")
        self.city=r["city"]
        self.country=r["country"]
        self.p=tenths(r["normal_p_mm"])
        self.t=tenths(r["normal_t_c"])
        self.total=sum(self.p)
        assert min(self.p)>=0 and self.total>0
        self.summer=sum(self.p[5:9])
        self.winter=sum(self.p[10:]+self.p[:2])
        self.peak3=quarters(self.p)
        self.max3=max(self.peak3)
        self.run=self.peak3.index(self.max3)
        self.hottest=quarters(self.t)
        self.heat=self.hottest.index(max(self.hottest))
        self.weighted=sum(t*p for t,p in zip(self.t,self.p))/self.total
        self.unweighted=sum(self.t)/12

    def summary(self):
        return dict(station=self.id,city=self.city,country=self.country,review=self.review,
                    latitude=self.raw["latitude"],longitude=self.raw["longitude"],elevation_m=self.raw["elevation_m"],
                    annual_sum_mm=self.total/10,jun_sep_mm=self.summer/10,nov_feb_mm=self.winter/10,
                    wettest_3mo=label(self.run),wettest_3mo_mm=self.max3/10,
                    wettest_3mo_percent=100*self.max3/self.total,
                    hottest_3mo=label(self.heat),hottest_3mo_mm=self.peak3[self.heat]/10,
                    p_weighted_monthly_mean_c=self.weighted/10,
                    equal_month_mean_c=self.unweighted/10,credit=SOURCE)

    def monthly(self):
        for k in range(12):
            yield dict(station=self.id,city=self.city,country=self.country,review=self.review,
                       month=k+1,monthly_mean_c=self.t[k]/10,precipitation_mm=self.p[k]/10,
                       source="Japan Meteorological Agency, ClimatView",normal_base="1991-2020")

    def citation(self):
        return dict(station=self.id,city=self.city,country=self.country,review=self.review,source_name=self.raw['source_name'],
                    credit="Japan Meteorological Agency, Tokyo Climate Center, ClimatView monthly normal",
                    accessed=REGISTER["accessed"],table_locator=self.raw["source_table"])


STATIONS=[Point(row) for row in REGISTER['stations']]
BY_ID={p.id:p for p in STATIONS}
assert len(BY_ID)==len(STATIONS)


def match(a,b):
    low,high=sorted((a.total,b.total))
    overlap=sum(min(x/a.total,y/b.total) for x,y in zip(a.p,b.p))
    shifted=[sum(min(a.p[i]/a.total,b.p[(i+k)%12]/b.total) for i in range(12)) for k in range(12)]
    assert isclose(shifted[0],overlap)
    # Bounds from rounding to one decimal place alone, measured in 0.05 mm.
    amin,amax=2*a.total-sum(x>0 for x in a.p),2*a.total+12
    bmin,bmax=2*b.total-sum(x>0 for x in b.p),2*b.total+12
    stable=max(10*amax-11*bmin,10*bmax-11*amin)<=0
    apart=max(10*amin-11*bmax,10*bmin-11*amax)>0
    return dict(station_a=a.id,city_a=a.city,station_b=b.id,city_b=b.city,
                annual_a_mm=a.total/10,annual_b_mm=b.total/10,
                ratio_larger_smaller=high/low,close_within_10_percent=(10*high<=11*low),
                monthly_overlap_percent=100*overlap,temperature_difference_c=abs(a.weighted-b.weighted)/10,
                best_rotation_months=shifted.index(max(shifted)),rotated_overlap_percent=100*max(shifted),
                review=a.review or b.review,
                rounding_test="within" if stable else "outside" if apart else "ambiguous")


def pairs():
    return [match(a,b) for a,b in combinations(STATIONS,2)]


def export():
    root=DOCS/'data'
    root.mkdir(exist_ok=True)
    for name,records in (
        ('stations', (s.summary() for s in STATIONS)),
        ('station-months', (r for s in STATIONS for r in s.monthly())),
        ('station-sources', (s.citation() for s in STATIONS)),
        ('station-pairs',pairs()),
    ):
        save_csv(root/(name+'.csv'),records)
    geo=dict(type="FeatureCollection",features=[])
    for p in STATIONS:
        data=p.summary()
        lat,lon=data.pop("latitude"),data.pop("longitude")
        geo["features"].append(dict(type="Feature",id=p.id,properties=data,
                                    geometry=dict(type="Point",coordinates=[lon,lat])))
    (root/'stations.geojson').write_text(json.dumps(geo,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    export()
    rows=pairs()
    print(f"{len(STATIONS)} stations, {len(rows)} comparisons")
    close=sorted((r for r in rows if r['close_within_10_percent']),key=lambda x:x['monthly_overlap_percent'])
    print("Within 10 percent:",len(close))
    for row in close:
        print(*(str(round(x,3)) if isinstance(x,float) else str(x) for x in list(row.values())[1:]))



# Hand-drawn locator only. The lines are approximate, especially near ports.
COAST=[(-16, 9),(-14.6, 10),(-15, 11.1),(-16.8, 12.4),(-16.6, 14),
 (-17.5, 14.75),(-16.5, 16.3),(-16.15, 18.3),(-16.45, 19.5),(-16, 20.2),
 (-17.05, 20.8),(-16.8, 22.3),(-15.9, 23.7),(-14.5, 26.1),(-13.1, 27.7),
 (-10, 29.3),(-9.65, 30.5),(-9.85, 31.4),(-9.25, 32.7),(-6.3, 34.4),
 (-5.9, 35.9),(-4.4, 35.2),(-2.2, 35.1),(0, 36),(2.6, 36.8),
 (5, 36.9),(7.7, 36.9),(9.8, 37.3),(10.4, 36.8),(11.1, 37),
 (10.6, 35.9),(11, 35.3),(10, 34.1),(10.6, 33.6),(12.2, 32.95),
 (13.3, 32.86),(15.1, 32.3),(15.7, 31.3),(17.2, 31.04),(18.7, 30.3),
 (19.8, 30.5),(20, 32.2),(21.7, 32.9),(23.1, 32.5),(25.2, 31.55),
 (27.3, 31.3),(29.2, 30.8),(30.4, 31.5),(32.4, 31.1),(33.7, 31.1),
 (34.45, 31.53),(34.86, 32.8),(35.14, 33.1),(35.5, 34.4),(35.95, 35.3),
 (35.92, 36.1),(36.2, 36.7),(35.6, 36.55),(34.8, 36.74),(34, 36.17),
 (33, 36.1),(32.2, 36.35),(31, 36.9),(30.6, 36.83),(30.5, 36.2),
 (29.1, 36.7),(27.4, 36.7),(27.3, 38),(27.7, 40),(46, 40),
 (46, 10),(43.1, 12.6),(42, 15),(41.3, 17.1),(39.35, 20.5),
 (38.72, 22.4),(37.3, 24.15),(36.25, 25.95),(35.3, 27.8),(34.98, 28.1),
 (35, 29.54),(34.78, 29.43),(34.4, 28.15),(34.2, 27.8),(33.03, 28.95),
 (32.48, 29.98),(32.56, 29.54),(33.75, 27.3),(35.2, 24.4),(37.1, 22.2),
 (37.28, 19.58),(38.4, 18.2),(39.5, 15.7),(40.9, 14),(40.9, 9)]

def coordinate(lon,lat):
    return (round((lon+21)*16,2),round((39-lat)*17.8,2))


def locator():
    coast=" ".join("%s,%s"%coordinate(*p) for p in COAST)
    layers=[f'<svg viewBox="0 0 1008 512" role="img" aria-label="Station locations across North Africa, the Sahel and Israel on a schematic coastline">',
            '<rect width="1008" height="512" fill="#deece8"/>',
            f'<polygon points="{coast}" stroke="#bd8e59" stroke-width="1.6" fill="#f4e8ca"/>']
    for lat in [15,25,35]:
        y=coordinate(0,lat)[1]
        layers.append(f'<path d="M0 {y} H1008" stroke="#527871" stroke-dasharray="3 5" opacity=".55"/>')
        layers.append(f'<text x="7" y="{y-6}" font-size="15" fill="#2a5048">{lat}°N</text>')
    for x,y,t in [(2,25,'S A H A R A'),(11,14.9,'S A H E L'),(16,35.1,'MEDITERRANEAN'),(-15.4,30.6,'ATLANTIC')]:
        x,y=coordinate(x,y)
        layers.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="16" letter-spacing="2" fill="#526057">{t}</text>')
    for s in STATIONS:
        x,y=coordinate(s.raw["longitude"],s.raw["latitude"])
        layers.append(f'<circle cx="{x}" cy="{y}" r="5.4" fill="#21453e" stroke="white" stroke-width="1.4">'
                      f'<title>{esc(s.city)} · {s.total/10:.1f} mm{" · verify May" if s.review else ""}</title></circle>')
    return ''.join(layers)+'<g id="highlights"></g></svg>'


def render():
    choices,rows,data=[],[],[]
    for s in sorted(STATIONS,key=lambda x:(x.country,x.city)):
        c=esc(s.city)+(" *" if s.review else "")
        nation=esc(s.country)
        choices.append(f'<option value="{s.id}">{nation} · {c}</option>')
        rows.append(f'<tr><th scope="row">{c}</th><td>{nation}</td><td>{s.id}</td>'
                    f'<td>{s.total/10:.1f}</td><td>{label(s.run)}</td><td>{s.max3/10:.1f}</td>'
                    f'<td>{s.weighted/10:.1f}</td></tr>')
        data.append(dict(city=s.city,country=s.country,id=s.id,altitude=s.raw["elevation_m"],p=s.p,t=s.t,
                         review=s.review,xy=coordinate(s.raw["longitude"],s.raw["latitude"])))
    page=(TEMPLATES/'atlas.html').read_text(encoding='utf-8')
    page=page.replace('@CISTERN@',(TEMPLATES/'cistern.html').read_text(encoding="utf-8"))
    return (page.replace('@POINTS@',json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<", r"\u003c"))
            .replace('@PICK@',''.join(choices)).replace('@MAP@',locator()).replace('@DATA@',''.join(rows)))

