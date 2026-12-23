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

## What it does not establish

Earlier transfers. The file gives only the latest one, so land a township acquired in 2009 and
has since sold, or that was re-recorded later, would not show a township's 2009 deed. The deed
index at the county recorder would settle that; it needs a user account and was not searched.
The file also does not say whether a parcel met the public-use test throughout.

## Currency

Current as of 2026-12-23.
