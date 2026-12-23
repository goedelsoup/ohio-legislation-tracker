---
name: "Allen County, Ohio parcel extract, October 8, 2026"
description: "The county GIS office's download file of every parcel, with owner, land-use code, latest transfer date, tax charged and delinquency. Read from the Internet Archive copy."
type: document
retrieved: 2026-12-23
ttl_days: 365
location:
  - kind: url
    value: https://web.archive.org/web/20261008171815id_/http://gis.allencountyohio.com/img/GIS/GovernmaxExtract.zip
artifacts:
  - sha256: 4e7ee2ff394d20d119d11e9f7ba215b5867cf7ee330dae035e83d44a4df3dfbd
    bytes: 6335553
    media_type: application/x-zip-compressed
    retrieved: 2026-12-23
    from: 0
---

## What it establishes

Read 2026-12-23 from the stored artifact.

- **What the file is.** One row for each of 55,691 parcels, exported October 8, 2026; the
  latest transfer in it is dated October 7, 2026. The county's own server did not answer, so
  the copy read is the Internet Archive's of the same day.
- **No township parcel has a 2009 date.** 294 rows name a township or its trustees, park
  district or cemetery as owner or taxpayer: 160 are land parcels and 134 are accounts
  numbered from 80- with no acreage. None has a sale or instrument date in 2009. The nearest
  are two Bath Township parcels on Sandusky Road (July 23, 2008) and two Richland Township
  parcels on Main Street, Beaverdam (October 8, 2010). In the whole file, 766 parcels carry a
  2009 date.
- **No township parcel has delinquent tax.** The delinquency column is zero on all 294,
  against 2,762 parcels countywide with a balance.
- **Placeholder dates.** 70 of the 160 land parcels carry January 1, 1990, which looks like a
  stand-in for an older or unknown date [inference]. All 70 are already coded exempt (630
  township or 690 graveyard).
- **Land not coded exempt.** 19 of the 160, of which 16 are charged some tax. Their dates run
  from 1992 to 2025, none in 2009.

## The sixteen taxed township parcels

Tax charged is from the file and totals $1,869.76; for some it is mostly special assessments.
Use is read from Esri aerial photos with the Ohio Department of Natural Resources' parcel
outlines drawn on, checked 2026-12-23; the photos date from April to November 2025, except Ada
Road, March 2021. The last column applies [RC 5709.08](orc-5709-08.md) and
[5709.14](orc-5709-14.md) to what the photos show and is [inference] throughout.

| Parcel | Township | Tax charged | What is there | Exemption |
|---|---|---|---|---|
| 26-2900-03-002.003 | Sugar Creek | $92.10 | Hadding Cemetery, named in the legal description | likely |
| 38-2300-01-004.001 | Jackson | $59.20 | Graves, beside the exempt graveyard on Ada Road | likely |
| 48-2000-04-008.001 | Auglaize | $188.10 | Part of the township building and yard; the rest is exempt | likely |
| 46-1412-02-014.001 | Shawnee | $15.82 | Corner of the Dixie Highway intersection | likely, as road |
| 46-1412-03-003.001 | Shawnee | $4.60 | Same intersection | likely, as road |
| 46-2305-01-002.001 | Shawnee | $4.60 | Same intersection | likely, as road |
| 46-2305-02-001.001 | Shawnee | $14.34 | Same intersection | likely, as road |
| 36-0712-12-004.000 | American | $485.88 | Lawn and shed behind the exempt 105 West Main Street building | plausible |
| 38-2111-02-005.000 | Jackson | $89.60 | Grass and trees near Lafayette Cemetery | plausible |
| 38-2111-02-006.000 | Jackson | $47.06 | Strip along Lafayette Cemetery | plausible |
| 47-1600-04-008.002 | Perry | $82.40 | Lawn and trees beside the exempt township buildings | plausible |
| 35-1000-02-008.001 | Marion | $72.12 | Narrow strip beside an exempt township parcel | plausible |
| 37-3600-04-012.000 | Bath | $235.36 | Empty mowed lot, acquired February 2025 | unknown |
| 48-3300-02-002.000 | Auglaize | $64.86 | Woods and grass, no visible use | unknown |
| 46-1505-03-003.000 | Shawnee | $382.46 | Cropland, valued by the county as farmland | doubtful |
| 47-0708-01-005.001 | Perry | $31.26 | Equipment that looks like the neighbor's | doubtful |

One comparison: American Township's 4.54 acres at 4239 Elida Road, acquired in 2022, was coded
farmland in the state's May 2023 parcel layer and is coded exempt in this file.

## What it does not establish

Earlier transfers. The file gives only the latest one, so land a township acquired in 2009 and
has since sold, or that was re-recorded later, would not show a township's 2009 deed. The deed
index at the county recorder would settle that; it needs a user account and was not searched.
The file also does not say whether a parcel met the public-use test throughout.

## Currency

Current as of 2026-12-23.
