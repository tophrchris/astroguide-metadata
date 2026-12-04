# AstroGuide Metadata

### Review-branch conflict recovery

The shared-manifest refresher covers Aerith, TNS, and the monthly
`automation/close-encounter-metadata` branch. Close encounters own the
`lunarEvents`, `planetTargetCloseEncounters`, and `cometCloseEncounters`
descriptors as one group. Refresh merges preserve all unrelated live families,
verify package/index/shard checksums, and refuse competing edits to the same
owned family or non-manifest conflicts. The monthly producer shares the
refresher's concurrency lock and reconciles newly published main changes
before pushing; changed comet inputs require a fresh generation run.

Local repair, while merging current main into the review branch:
`python3 scripts/reconcile_metadata_manifest.py . closeEncounters`.
Then run all three encounter generators with `--validate-only`, stage the
resolved manifest, and complete the normal merge. This does not approve or
publish data by itself; merging the reviewed PR remains the publication gate.

This repository is the lightweight hosted metadata origin for AstroGuide.

The app always ships with bundled metadata snapshots as its offline and release-safety baseline. Files published here are optional validated override packages for small JSON metadata families such as seasonal recommendation candidates, target metadata overlays, equipment catalog metadata, comet snapshots, transient event feeds, and lunar event data.

Large or asset-heavy payloads do not belong in this repository. In particular, this origin should not host `catalog.sqlite`, sky-brightness grid binaries, survey atlas images, or payloads that require resumable downloads or user-visible storage management.

Human-curated source inputs for generated metadata packages may live under
`sources/` when they are small enough for normal Git review. AstroGuide clients
consume only the validated runtime packages under `v1/packages`.

## Layout

```text
CNAME
v1/channels/stable/manifest.json
v1/packages/target-metadata/target_metadata_overlay_v1.json
v1/packages/target-neighborhoods/target_neighborhood_definitions_v1.json
v1/packages/target-images/target_image_assets_v1.json
v1/assets/target-images/{assetOwnerTargetID}/{assetId}/thumbnail-160.jpg
v1/assets/target-images/{assetOwnerTargetID}/{assetId}/thumbnail-320.jpg
v1/assets/target-images/{assetOwnerTargetID}/{assetId}/hero.jpg
v1/packages/equipment/equipment_catalog_v1.json
v1/packages/equipment/astrophotography_equipment_catalog_v1.json
v1/packages/equipment/astrophotography_equipment_sanitized_catalog_v1.json
v1/packages/telescope-reference-prices/telescope_reference_prices_v1.json
v1/packages/dark-sky-places/dark_sky_places_v1.json
v1/packages/star-party-astrosites/star_party_astrosites_v1.json
v1/packages/comets/comet_snapshot_v1.json
v1/packages/comet-orbit-geometry/comet_orbit_geometry_v1.json
v1/packages/planet-catalog/planet_catalog_v1.json
v1/packages/lunar-events/lunar_event_metadata_v1.json
v1/packages/lunar-events/shards/lunar_events_YYYY_MM_v1.json
v1/packages/full-moon-name-aliases/full_moon_name_alias_metadata_v1.json
v1/packages/planet-target-close-encounters/planet_target_close_encounter_metadata_v1.json
v1/packages/planet-target-close-encounters/shards/planet_target_close_encounters_YYYY_MM_v1.json
v1/packages/comet-close-encounters/comet_close_encounter_metadata_v1.json
v1/packages/comet-close-encounters/shards/comet_close_encounters_YYYY_MM_v1.json
v1/packages/transients/transient_opportunities_v1.json
v1/packages/seasonal-recommendations/seasonal_recommendation_candidates_north_mid_30_60n_v1.json
sources/target-metadata-overlay/2026-05-curated-workbooks/
sources/telescope-reference-prices/{config,estimates,overrides}.json
sources/star-party-astrosites/records/{stable-id}/record.json
reports/telescope-reference-prices/latest.json
```

The stable manifest is served at:

```text
https://metadata.astroguide.space/v1/channels/stable/manifest.json
```

Package entries include schema, family, package version, checksum, byte size, app compatibility, cache TTL, and fallback notes. The app validates package descriptors and payload envelopes before caching remote data.

## Scheduled Refresh Workflows

Generated metadata refreshes run as review-first GitHub Actions. Scheduled jobs
do not publish directly to the stable channel; they regenerate package files,
validate them, and open or update a pull request for review.

- `update-aerith-comet-metadata.yml` refreshes comet detail metadata weekly.
- `update-telescope-reference-prices.yml` refreshes telescope reference prices weekly.
- `update-close-encounter-metadata.yml` refreshes lunar, planet-target, and
  comet close-encounter packages monthly from the checked-in iOS catalog and
  comet snapshot.
- `update-tns-transient-review.yml` builds a review-only TNS transient
  opportunity queue every day, capped at five candidates by default. It opens
  the queue for human review and does not automatically publish it to the
  stable manifest or app.

The TNS workflow routes its fetches through a Tailscale exit node before it
contacts TNS, because TNS bot access is tied to an approved outbound IP. The
GitHub runner joins the tailnet as an ephemeral `tag:github-actions` node,
selects the configured exit node, verifies the resulting public IP, and only
then downloads staged TNS deltas. Required repository secrets:

- `TNS_USER_AGENT`: the approved full `tns_marker{...}` user-agent string.
- `TNS_API_KEY` (optional): the matching TNS Bot API key. When present, the
  already-ranked top five candidates receive bounded Get Object enrichment;
  without it, the queue still includes staged-feed and AstroGuide catalog
  context and marks detailed fields unavailable.
- `TS_OAUTH_CLIENT_ID` and `TS_OAUTH_SECRET`: Tailscale OAuth client
  credentials with writable auth-key scope and access to `tag:github-actions`.
- `TS_EXIT_NODE`: the Tailscale machine name or 100.x address of the approved
  exit node, currently expected to be Chris's iMac.
- `TS_EXPECTED_PUBLIC_IP`: the exit node's public WAN IP, also registered in
  the TNS bot IP allowlist.

The close-encounter workflow checks out `tophrchris/DSOPlanneriOS` beside this
repository so generators can read the app catalog. If the default workflow
token cannot read that repository, configure a `DSOPLANNERIOS_READ_TOKEN`
repository secret with read-only access.

The close-encounter workflow covers the systematic Dynamic to Static and
Dynamic to Dynamic event families currently modeled by AstroGuide: Moon/DSO,
Moon/planet, Moon/comet, planet/DSO, comet/DSO, comet/Moon, and comet/planet.
It intentionally skips DSO/DSO pairings because catalog targets are static, and
it does not harvest new comet inputs; the comet snapshot package should be
reviewed separately.

## Building the TNS Transient Review Queue

The TNS review builder consumes staged daily CSV/ZIP deltas, retains the newest
`lastmodified` row per `objid`, rejects known contaminants, and scores recent
objects with an AstroGuide catalog subject within 2 degrees. Proximity is
always labeled a `near_field` / **near-field match** unless TNS explicitly
supplies matching host evidence.

```bash
python3 scripts/build_tns_transient_review_queue.py \
  --catalog ../DSOPlanneriOS/App/Resources/Catalog/catalog.sqlite \
  --as-of 2026-09-09 \
  path/to/tns_public_objects_20260908.csv.zip \
  path/to/tns_public_objects_20260909.csv.zip
```

The builder emits dated JSON and Markdown under `outputs/transients/review/`.
These remain immutable decision-support artifacts. Curated status lives in
`outputs/transients/review/transient-review-decisions-v1.json`; the scheduled
review workflow converts every still-active `approved` entry into the runtime
source, stable `transientEventFeed` package, and manifest in the same PR.
Merging that PR publishes the approved set through the normal metadata hosting
path. Fetching requires the approved full marker in the
`TNS_USER_AGENT` environment variable. See
[`docs/tns-transient-review-queue-v1.md`](docs/tns-transient-review-queue-v1.md)
for the source contract, scoring policy, and automation boundary.

If TNS omits an individual staged date, the bounded fetch records a warning and
continues with the available dates. The run still fails when the entire
requested window is unavailable.

To regenerate and validate the approved runtime feed locally:

```bash
python3 scripts/apply_tns_transient_review_decisions.py
python3 scripts/publish_tns_transient_opportunities.py \
  --source outputs/transients/runtime/transient_opportunities_v1.json

python3 scripts/apply_tns_transient_review_decisions.py --check
python3 scripts/publish_tns_transient_opportunities.py --validate-only
```

The promoted package is published as the `transientEventFeed` dynamic metadata
family and keeps individual opportunity `activeWindow` expirations as the final
display guard.

## Rebuilding Target Metadata Packages

Target metadata overlay and neighborhood packages are generated from the app's bundled target metadata resources:

```bash
scripts/build_target_metadata_packages.py --app-repo ../DSOPlanneriOS
```

The builder writes the package envelopes, refreshes the stable manifest, and recalculates byte sizes and SHA-256 checksums.

## Rebuilding Target Image Asset Packages

The `targetImageAssets` package is generated from an approved AstroGuide
Capture Harvest package. It publishes metadata-hosted 160 px thumbnails, 320 px
thumbnails, and hero crops while keeping the core app catalog URL-free:

```bash
scripts/build_target_image_package.py \
  --source-package /path/to/astroguide-capture-package-YYYY-MM-DD-NN

scripts/build_target_image_package.py --validate-only
```

The builder validates the source package, verifies all source image hashes,
copies de-duplicated JPEG assets under `v1/assets/target-images/`, writes the
runtime package envelope, refreshes the stable manifest, and validates checked-in
asset paths, byte sizes, SHA-256 hashes, counts, shared assets, and manifest
linkage.

The package contract and downstream consumer boundary are documented in
[`docs/target-image-assets-v1.md`](docs/target-image-assets-v1.md).

## Rebuilding Equipment Catalog Packages

The equipment catalog packages are generated from the app's bundled smart
telescope/filter catalog and Telescope Workshop optics/imaging component
catalog:

```bash
scripts/build_equipment_catalog_package.py --app-repo ../DSOPlanneriOS --package all
```

The builder writes the equipment package envelopes, refreshes the stable
manifest, and recalculates byte sizes and SHA-256 checksums.

Metadata-only optical/camera additions live in
`sources/equipment/astrophotography_additions.json`, with canonical IDs and
manufacturer provenance. The builder includes them in both raw and sanitized
Telescope Workshop packages. Conflicting bundled IDs fail rather than silently
overwriting specifications. These entries do not require an iOS release.

To update only the Telescope Workshop optics/imaging package, use:

```bash
scripts/build_equipment_catalog_package.py --app-repo ../DSOPlanneriOS --package astrophotography
```

The app consumes the raw Telescope Workshop package above and applies the
bundled curation rules at runtime. A second sanitized projection is available
for other consumers, review tools, and web experiences that need the same rows
the app renders without re-implementing the app's filtering logic:

```bash
scripts/build_equipment_catalog_package.py --app-repo ../DSOPlanneriOS --package astrophotography-sanitized
```

## Refreshing Telescope Reference Prices

The optional `telescopeReferencePrices` package joins to both production
telescope catalogs: cleansed optical tubes by canonical `component_id` and
smart telescopes by their existing equipment-catalog `id`. It provides
approximate USD-normalized new-retail reference values rounded to $50 for
portfolio visualization—not live offers or retailer comparisons. Every
eligible canonical telescope receives one record, so missing estimates remain
safe explicit nulls. Published rows contain no retailer names, product URLs,
or affiliate URLs.

Run a search-grounded refresh, target one announcement-time telescope, rebuild
offline from retained estimates, or validate the generated package:

```bash
OPENAI_API_KEY=... python3 scripts/update_telescope_reference_prices.py
OPENAI_API_KEY=... python3 scripts/update_telescope_reference_prices.py \
  --equipment-id CANONICAL_ID --force
python3 scripts/update_telescope_reference_prices.py --offline
python3 scripts/update_telescope_reference_prices.py --validate-only
```

Curator-reviewed structured evidence can be bulk-imported without retaining
source URLs or source identities in repository state:

```bash
python3 scripts/import_telescope_reference_prices.py /secure/path/curated-evidence.json
python3 scripts/import_telescope_reference_prices.py \
  /secure/path/curated-evidence.json --write
```

The weekly workflow opens or updates a reviewable PR and never writes directly
to `main`. Configuration, curator overrides, retained estimates, the public
package, and scan diagnostics remain separate.

The contract, qualification policy, source/compliance decisions, freshness
rules, override examples, and operational runbook are in
[`docs/telescope-reference-prices-v1.md`](docs/telescope-reference-prices-v1.md).

## Telescope Official Product Links

The optional `telescopeOfficialProductLinks` package keeps official
manufacturer and brand-owner product pages separate from the equipment and
reference-price catalogs. Records join only by canonical `equipment_id`; a
missing page remains an explicit `null`, and consumers hide the link instead
of substituting a retailer or guessing a URL.

The initial artifact is the reviewed output of a one-time pass across the top
ten manufacturers in the portfolio's backyard-market projection plus the
canonical smart-telescope profiles. No crawler or recurring collection job is
included. The contract, scope, collection rules, and coverage limitations are
documented in
[`docs/telescope-official-product-links-v1.md`](docs/telescope-official-product-links-v1.md).

## Rebuilding Star Party AstroSites

The optional `starPartyAstroSites` package is built from small, independently
reviewable source records. Each record combines portable AstroSite venue fields
with source-grounded descriptions, public-location provenance, official links,
and concrete dated event instances:

```bash
python3 scripts/build_star_party_astrosite_package.py
python3 scripts/build_star_party_astrosite_package.py --validate-only
```

This family is curator-maintained; no crawler or scheduled refresh is included.
The schema, AstroSite compatibility boundary, add-an-entry workflow, initial
coverage, privacy policy, and media-rights rules are documented in
[`docs/star-party-astrosites-v1.md`](docs/star-party-astrosites-v1.md).

## Rebuilding Planet Catalog Packages

The planet catalog package is generated from the app's bundled dynamic metadata snapshot:

```bash
scripts/build_planet_catalog_package.py --app-repo ../DSOPlanneriOS
```

The builder writes the planet catalog package envelope, refreshes the stable manifest, and recalculates byte size and SHA-256 checksum.

## Rebuilding Lunar Event Packages

The lunar event metadata package is generated from the app's bundled catalog SQLite database plus Skyfield/JPL ephemerides:

```bash
python3 -m venv /tmp/astroguide-lunar-events-venv
/tmp/astroguide-lunar-events-venv/bin/python -m pip install -r scripts/requirements-lunar-events.txt
/tmp/astroguide-lunar-events-venv/bin/python scripts/build_lunar_event_package.py \
  --app-repo ../DSOPlanneriOS \
  --start-date 2026-08-05T00:00:00Z \
  --end-date 2028-08-05T00:00:00Z
```

The payload uses the `lunarEvents` dynamic metadata family. The manifest points
at a compact JSON index, and the index points at monthly compact JSON event
shards so clients can fetch only the visible timeline range. This is optimized
for the Lunar Mode default of the next 30 days rather than forcing a two-year
decode up front.

The DSO close-encounter candidate set is intentionally presentation-focused:
curated target metadata and curated seasonal recommendation rows, named target
neighborhood showcase IDs, Messier targets, and NGC/IC targets with known
magnitude at or brighter than 10.0. Unknown-magnitude back-catalog targets are
excluded unless they are explicitly covered by those curated/showcase sources.

Event shards remain compact JSON instead of CSV. CSV is thinner for a flattened
export, but these lunar events carry nested subject, Moon, eclipse, and timing
details that map cleanly to Codable-style app models and leave room for schema
evolution without parallel sidecar files or embedded JSON columns. The monthly
compact JSON shards are small enough for lightweight dynamic fetch and decode.

The package includes Moon close encounters with filtered catalog DSOs and major
planets, lunar eclipses, and lunar phase markers. It intentionally does not
publish supermoon or micromoon labels or booleans; app clients should derive
those dynamically from full-moon distance or apparent diameter only for rows
they display.

## Rebuilding Full Moon Name/Alias Packages

The `fullMoonNameAliases` catalog is generated from a small, reviewed source
file in this repository. It provides 12 UTC Gregorian-month entries, a fixed
North American Popular primary name, and source-attributed aliases from the
mixed-provenance popular alternatives, English / Medieval, and Modern Pagan
libraries:

```bash
python3 scripts/build_full_moon_name_alias_package.py
python3 scripts/build_full_moon_name_alias_package.py --validate-only
```

The package contains names and provenance only. Clients calculate the
New-Moon-to-New-Moon cycle, contained Full Moon, phase events, seasonal labels,
distance categories, eclipses, close encounters, and observer-specific
circumstances at runtime. Duplicate alias text is collapsed for display while
independent library/source claims remain attached.

The package contract, source caveats, and app-consumer boundary are documented
in [`docs/full-moon-name-aliases-v1.md`](docs/full-moon-name-aliases-v1.md).

## Rebuilding Planet/Target Close-Encounter Packages

The `planetTargetCloseEncounters` package is generated from the same catalog,
target canonicalization, presentation-focused candidate filter, Skyfield/JPL
ephemeris dependency, and monthly shard philosophy as `lunarEvents`:

```bash
/tmp/astroguide-lunar-events-venv/bin/python \
  scripts/build_planet_target_close_encounter_package.py \
  --app-repo ../DSOPlanneriOS
```

By default the generator publishes the next 24 months of global/geocentric
closest approaches for Mercury through Neptune at a maximum separation of 5
degrees. It does not include comets or meteor showers. Site, nighttime,
altitude, horizon/obstruction, and observability filtering remain app-side.

The index and shard schema, event-ID convention, candidate-filter rationale,
and DSOPlanneriOS integration boundary are documented in
[`docs/planet-target-close-encounters-v1.md`](docs/planet-target-close-encounters-v1.md).

## Rebuilding Comet Orbit Geometry Packages

The `cometOrbitGeometry` package wraps the bundled comet orbit/trajectory
geometry contract in a hosted metadata envelope, separate from `cometSnapshot`:

```bash
scripts/build_comet_orbit_geometry_package.py --app-repo ../DSOPlanneriOS
scripts/build_comet_orbit_geometry_package.py --validate-only
```

The package preserves the comet snapshot stable IDs, coordinate/sample frame
metadata, rendering kind, heliocentric path samples, dated heliocentric samples,
and anti-solar tail model metadata. Long-period, non-periodic, hyperbolic,
parabolic, or poorly closed objects remain `trajectoryArc` records.

The package contract is documented in
[`docs/comet-orbit-geometry-v1.md`](docs/comet-orbit-geometry-v1.md).

## Rebuilding Comet Close-Encounter Packages

The `cometCloseEncounters` package publishes comet close encounters using the
systematic Dynamic to Static and Dynamic to Dynamic models: comet snapshot
ephemeris streams against static AstroGuide catalog target groups, plus
Skyfield/JPL Moon and major-planet positions.

```bash
/tmp/astroguide-comet-events-venv/bin/python \
  scripts/build_comet_close_encounter_package.py \
  --app-repo ../DSOPlanneriOS

/tmp/astroguide-comet-events-venv/bin/python \
  scripts/build_comet_close_encounter_package.py --validate-only
```

The generated `2026-08-11` package contains 298 true-UTC closest-approach events
across 12 monthly shards: 247 Comet to DSO events and 51 Comet to Moon/major
planet events. It intentionally does not generate DSO to DSO events.

The package contract is documented in
[`docs/comet-close-encounters-v1.md`](docs/comet-close-encounters-v1.md).

## Rebuilding Comet Snapshot Packages

The comet snapshot package can be generated from the app's bundled comet seed and ephemeris resources:

```bash
scripts/build_comet_snapshot_package.py --app-repo ../DSOPlanneriOS
```

It can also publish a generated `cometSnapshot` package from the AstroActive comet/lunar close-pass experiment:

```bash
scripts/build_comet_snapshot_package.py \
  --source-package /Volumes/AstroActive/nsns_experiments/comet_lunar_close_passes_2026/outputs/comet_snapshot_next365_cobs_horizons_20_package.json
```

Aerith's weekly comet pages can be normalized as a small review/source snapshot
and then used to enrich the hosted comet package with near-real-time magnitude
updates:

```bash
scripts/build_aerith_comet_source.py \
  --output sources/comets/aerith_current_comets_v1.json

scripts/build_comet_snapshot_package.py \
  --source-package /Volumes/AstroActive/nsns_experiments/comet_lunar_close_passes_2026/outputs/comet_snapshot_next365_cobs_horizons_20_package.json \
  --aerith-source sources/comets/aerith_current_comets_v1.json \
  --apply-aerith-magnitudes \
  --package-version comet-snapshot-v1-YYYY-MM-DD-cobs-horizons-20-aerith
```

Aerith permission was received from Seiichi Yoshida on 2026-08-15 for the
requested AstroGuide use: comet designation/name, Aerith detail-page URL,
current and next-week magnitude estimates, and small cached copies of selected
weekly comet thumbnail/images. Aerith should be credited where shown, with links
back to the relevant detail page.

Do not hotlink Aerith images from app clients. The comet snapshot package keeps
Aerith image URLs as source references only. Publish approved image copies and
per-comet brightness/commentary payloads through the lazy comet detail package:

```bash
scripts/build_comet_detail_metadata_package.py \
  --source-package v1/packages/comets/comet_snapshot_v1.json \
  --aerith-source sources/comets/aerith_current_comets_v1.json \
  --orbit-geometry v1/packages/comet-orbit-geometry/comet_orbit_geometry_v1.json \
  --image-limit 50 \
  --package-version comet-detail-metadata-v1-YYYYMMDD-aerith

scripts/build_comet_detail_metadata_package.py --validate-only
```

The builder writes the comet package envelope, per-comet shards, cached Aerith
image assets, and stable-manifest descriptor while preserving other manifest
packages. The detail index carries list-friendly summaries for visibility
state, brightness trend/range, orbital classification, and ephemeris windows;
full brightness/commentary/media payloads remain in lazy per-comet shards.

## Refreshing Aerith Comet Detail Metadata

Aerith comet detail metadata is refreshed by a scheduled GitHub Actions workflow
every Monday. The workflow can also be run manually from the Actions tab. It
fetches Aerith's weekly bright-comet pages, compares the normalized source data
against the checked-in snapshot, and opens or updates an `automation/aerith-comet-metadata`
pull request only when the comet data materially changes.

The local equivalent is:

```bash
scripts/update_aerith_comet_metadata.py
scripts/build_comet_detail_metadata_package.py --validate-only
python -m unittest tests/test_aerith_comet_source.py tests/test_comet_detail_metadata_package.py
```

The automation preserves the permission and attribution requirements documented
for Aerith: cached image assets are served from AstroGuide metadata, not
hotlinked, and the generated metadata retains Aerith / Seiichi Yoshida credit
plus the relevant Aerith detail-page URLs.

## Operational Notes

Metadata changes should be reviewed through pull requests against this repository. After GitHub Pages publishes the merged branch, AstroGuide clients can silently refresh compatible packages. If the origin is unavailable or validation fails, the app continues using the bundled snapshot.

Candidate approval, hold, and rejection comments on TNS review PRs are documented in
[PR-comment candidate decisions](docs/metadata-review-comments.md), including activation,
revision-bound commands, historical replay, and the merge-to-publish gate.
