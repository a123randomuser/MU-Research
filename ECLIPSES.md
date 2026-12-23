# Which day gets the eclipse?

A day index is simple until an event crosses midnight. This case study fixes the event definition and date scale before comparing positions.

## Data and attribution

The [CSV](eclipses.csv) contains selected numerical fields from the NASA Goddard Space Flight Center Five Millennium Catalogs of Solar and Lunar Eclipses, credited to Fred Espenak and Jean Meeus. The UT date column is calculated here. Catalogue numbers are meaningful within each eclipse type.

| Catalogue | 1900 only | 1901–2000 | 2001–2099 |
|---|---|---|---|
| Solar | [1801–1900](https://eclipse.gsfc.nasa.gov/SEcat5/SE1801-1900.html) | [1901–2000](https://eclipse.gsfc.nasa.gov/SEcat5/SE1901-2000.html) | [2001–2100](https://eclipse.gsfc.nasa.gov/SEcat5/SE2001-2100.html) |
| Lunar | [1801–1900](https://eclipse.gsfc.nasa.gov/LEcat5/LE1801-1900.html) | [1901–2000](https://eclipse.gsfc.nasa.gov/LEcat5/LE1901-2000.html) | [2001–2100](https://eclipse.gsfc.nasa.gov/LEcat5/LE2001-2100.html) |

Include all 452 solar events (09281–09732) and 457 lunar events (09420–09876), including penumbral eclipses. Future dates are predictions. The catalogue timestamp is greatest eclipse in dynamical time. Subtract the tabulated ΔT in seconds, then take the UT calendar date. Local visibility plays no role.

Solar event 09694 reaches greatest eclipse on 15 July 2083 at 00:14:23 TD. Subtracting 165 seconds yields 00:11:38 UT. The earlier exploration assigned 14 July using the new moon instant. Moving this one record to 14 July would occupy position 192 and leave other events at 193, increasing the count to 125. The script uses greatest eclipse throughout.

## A reproducible index

For each calendar date d, set the position to `1 + ((days since 2012-12-21 + 159) mod 260)`. Leap days count. Changing the anchor rotates every position equally, preserving occupancy and opposite pairs.

Across 130 pairs (k, k + 130), 124 have one occupied end and six have neither. A different observation window may produce a different result.

## Do eclipses return on exactly the same position?

For each starting eclipse, add a fixed number of 260-day rounds. Exclude targets after 31 December 2099. Count only events on that exact UT date. Intermediate eclipses do not disqualify a pair.

| Offset | Eligible starts | Same type | Other type | No eclipse |
|---|---:|---:|---:|---:|
| 4,680 days (18 rounds) | 849 | 0 | 322 | 527 |
| 11,960 days (46 rounds) | 758 | 588 | 0 | 170 |

At 46 rounds, all 588 observed returns preserve type, yet 170 eligible starts have no return. These are different denominators. Type means solar or lunar, regardless of magnitude.

A mean synodic month of [29.530589 days](https://eclipse.gsfc.nasa.gov/SEsaros/SEsaros.html) places these offsets near 158.48 and 405.00 lunar months respectively. This helps explain phase agreement when an eclipse occurs. Phase alone cannot ensure an eclipse.

The offsets were selected during exploration. This is a retrospective check, with overlapping observations and no independent forecast validation. The script verifies the local extract and arithmetic. It does not recompute the underlying orbital predictions.
