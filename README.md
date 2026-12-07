# NHL Rink Report: height and weight by position

An interactive, single-file dashboard showing the height and weight of every player on the 32 current NHL rosters, laid out on a to-scale NHL rink as four rainclouds (goalies, defensemen, wingers, centers).

**Live:** https://lstehlik2809.github.io/nhl-height-weight-rink/

## What it does

- **Rink view:** one raincloud per position on a shared scale (smoothed distribution, box for the middle 50% with the median, one dot per player).
- **Switchers and filters:** height or weight, cm·kg or ft-in·lb, conference, division.
- **Player search:** pick a player (or click a dot) to see him as a puck and what share of each position he is taller or heavier than.
- **Height × weight tab:** scatterplot for the selected population, with correlation and slope per position.
- **Takeaway cards** and the numbers table update with every filter. The players in view can be downloaded as CSV.

## Data

Rosters from the NHL's public web API (`api-web.nhle.com/v1/roster/{team}/current`), with conference and division from `/v1/standings/now`. Snapshot taken **5 Dec 2026**. Heights and weights are the NHL-listed values in whole inches and pounds; metric values are converted from them. Listed values are not independently measured and may be out of date.

This is an independent project and is not affiliated with or endorsed by the NHL.

## Refreshing the data

```bash
python data/fetch.py raw                                  # download all 32 rosters into ./raw
python data/build_data.py raw data/nhl_data.json          # build the compact player table
```

Then replace the `/*__DATA__*/null` placeholder in `data/template.html` with the contents of `data/nhl_data.json` and save the result as `index.html`.
