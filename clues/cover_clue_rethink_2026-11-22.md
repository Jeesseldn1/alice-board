# Cover + clue rethink (22 Nov 2026) — Grok Bot draft (Richot independent file pending)

## Exact French

**Clue 1:** « Une image vaut mille mots mais huit images en valent quatorze. »

**Clue 10:** « les 14 premiers mots sont contenus dans les images du livre, prises dans l'ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. Les 13e et 14e mots sont sur la couverture. »

## Own reading (before comparing)

1. Eight images → fourteen solution words for slots 1–14.
2. Those fourteen are all inside images, in appearance order.
3. Slots 13–14 are on the cover. So the cover is one of the eight images, and it is last in order (after the interior seven).
4. « Sur la couverture » names the place; it does not by itself say front-only vs wrap. But « images » in the same clue has to still be true of 13–14. A prose back-blurb is a weak image.
5. The Trinity sentence (million / minutes / opinions) teaches the filter for image-words. Applying that filter *inside the cover image* is legitimate; applying it across cover+interiors is the usual Trinity.

## Cover BIP39 (see cover_bip39_filter_2026-11-22.md)

- Front image: énergie, monnaie, pierre (3).
- Front+back raw: 8 unique / 17 hits.
- Once-only across F+B: **économie, passion, science, théorie** (4) — and monnaie/pierre die.

## Sharp gap: G9a did not cleanly test the back-cover pool

G9a's template put `monnaie pierre` into **slots 1–12**, then used the four back words as 13–14. So the 240 phrases did **not** cross the back-cover 13–14 pool with a real picture-derived 1–12. Richot's J1 (classic/H1 × 12 back pairs) is still new.

## Best leads (testable)

### Lead 1 — PRIMARY (cheap, untested clean)
**Rule:** Cover = whole wrap for « couverture »; apply once-only on the wrap; 13–14 = ordered pair from {économie, passion, science, théorie}; 1–12 = H1 classic-7 rosters; rest = standard frame (vision/vitesse ×2, accepter, sommaire 20 or 49, énergie/physique, open always win).
**Count:** 30 × 12 × 2 × 20 = **14,400** (or ×49 = 35,280).
**Evidence:** Same once-only instinct that drops public×2; user rightly rejected "only monnaie/pierre survive."
**Refute:** Clue 10's « images » — back is prose, not a figure (LockitBanit). If that holds, Lead 1 is wrong.
**Status:** ON HOLD as Richot J1 until user says go.

### Lead 2 — Front-cover 3-choose-2, no énergie ban
**Rule:** 13–14 = any ordered pair from {énergie, monnaie, pierre} (6 pairs) × H1 × standard.
**Count:** 30 × 6 × 2 × 20 = **7,200**.
**Evidence:** Dropping énergie is the softest step (circular with 20–21, or Trinity scope). Hunters' default énergie+monnaie has not been swept against H1.
**Refute:** énergie fails « plusieurs fois dans les images » hard (cover+p17+p37+p116).
**Status:** Partial coverage only; worth a clean H1 pass.

### Lead 3 — Membership / edition (not cover)
**Rule:** Keep cover as monnaie/pierre; reopen which 7 interiors and which filter build 1–12, restricted to launch-print pictures only (no p24/p41/p50/p95).
**Evidence:** Edition research (Richot J + recon): later editions only ADD pictures; classic 7 are stable.
**Refute:** Already heavily searched (G24–G26, I1). Value is residual membership rules, not new pictures.

## What is NOT valuable right now
- Expanding Olympic years beyond the four bio candidates (user correctly killed G26-c full).
- Re-testing monnaie/pierre alone against more 1–12 noise.
- Treating back cover as an 8th *instead of* front without a filter story (raw back has énergie×6).

## Recommendation
Ship **Lead 1** (J1, 14.4k) and **Lead 2** (7.2k) as one Termux pack, solid-first: Lead 2 first (front-cover logic stronger on « images »), then Lead 1. Total ~22k phrases, minutes on device.
