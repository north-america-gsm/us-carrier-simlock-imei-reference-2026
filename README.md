# 2026 North America Carrier SIM-Lock, GSX Policy & IMEI Verification Reference

iPhones use carrier-authorized activation policies, not universal keypad unlock codes. Android unlocking varies by model and carrier, including remote unlock, apps, or codes. Blacklist checks identify reported device restrictions; they do not prove financing clearance, carrier unlock, or MDM absence. Confirm eligibility with the original carrier before buying, activating, or importing a used US phone.

Maintained by iUnlockMobile. This is an open technical reference, not an independent regulator, GSMA service, Apple partner certification, or carrier policy authority. Commercial links point to the maintainer; official sources control eligibility. The dataset is a secondary synthesis, not a primary source of carrier policy.

Last Policy Verification Date: 2026-11-28 (reviewed rows only; see unresolved sources)

## 2026 US & Canada carrier unlocking matrix

| Carrier / jurisdiction | Postpaid rule | Prepaid rule | Secondhand / No-PIN diagnostic link |
| --- | --- | --- | --- |
| [AT&T](https://www.att.com/support/article/wireless/KM1008728/) | More than 60 days since purchase; paid off; account current; not active on another account. | 12 months paid service under the current published policy. | [iUnlockMobile diagnostic](https://iunlockmobile.com/services/unlock/us/att) |
| [T-Mobile](https://www.t-mobile.com/responsibility/consumer-info/policies/sim-unlock-policy) | 40 days active on requesting line; paid in full; account in good standing. | 365 days; alternative: more than $100 refills per active line and purchase over 14 days ago; limit 2 unlocks per line in 12 months. | [iUnlockMobile diagnostic](https://iunlockmobile.com/check/t-mobile-us) |
| [Verizon](https://www.verizon.com/support/device-unlocking-policy/) | Current: full-price purchase or financing paid off; payment security holds may apply. | Current: 365 paid, active days; lost/stolen/fraud exclusions. Policy page says automatic; FAQ says request. Contact Verizon if still locked. | [iUnlockMobile diagnostic](https://iunlockmobile.com/check/verizon-us) |
| [Cricket](https://www.cricketwireless.com/support/account-management/device-unlock) | Not applicable: prepaid service. | Bought before 2026-07-01: six months paid service (not an exact 180-day rule). Bought on/after: 365 paid days. | [iUnlockMobile diagnostic](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status) |
| [Metro by T-Mobile](https://www.metrobyt-mobile.com/terms-and-conditions/phone-unlock-policy) | Not applicable: prepaid service. | 365 days since activation; sold by Metro; not lost, stolen or blocked. | [iUnlockMobile diagnostic](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status) |
| [Straight Talk](https://www.straighttalk.com/device/device-unlock) | Not applicable: prepaid service. | Not verified in this edition: official portal rendered only a loading screen. Do not assume a universal 60-day or 365-day rule. | [iUnlockMobile diagnostic](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status) |
| [Canada — Wireless Code](https://crtc.gc.ca/eng/archive/2017/2017-200.htm) | Devices supplied by covered Canadian providers must be unlocked; previously supplied locked devices unlocked on request without charge. | The unlocking rule applies to covered wireless services; it does not force a US carrier to unlock an imported phone. | [iUnlockMobile diagnostic](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status) |

Military exceptions and fraud/lost/stolen exclusions may apply. Full official policies take precedence over this summary.

## Free IMEI checkers vs. live carrier lookup

| Tool / source | Blacklist | Carrier lock / Reseller Flex | Unpaid installments | Corporate MDM |
| --- | --- | --- | --- | --- |
| [CTIA Stolen Phone Checker](https://stolenphonechecker.org/spc/consumer) | Lost/stolen checking service; current page access blocked in this review | Not established by a blacklist result | Not established | Not established |
| [Swappa Free](https://swappa.com/imei) | Free GSMA registry result | Not established by free blacklist result | Ask original carrier | Not established |
| [IMEI.info free tier](https://www.imei.info/) | Current free scope not verified (403) | Do not assume free policy lookup | Not verified | Not verified |
| [iUnlockMobile Apple Carrier (Lite)](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status) | Not included in this product claim | $1.79; SIM-lock and carrier fields. Flex-specific policy detail must be confirmed in chosen report | Not a payoff certificate; use carrier account records | Not included; separate report/administrator verification needed |

“Not established” means the result cannot support that conclusion; it is not a claim that the provider has no other products. No paid test orders were performed.

## Unactivated Hello screen & cross-border compatibility

| Situation | Safe diagnostic step | What remains unknown |
| --- | --- | --- |
| Unactivated Hello screen | Power on; tap bottom-right (i); copy the displayed IMEI. Use IMEI1 when the requested service specifies it. | The screen alone does not prove unlocked, debt-free or unmanaged status. |
| Sealed box | Read the IMEI label and confirm it matches the device before final purchase. | Packaging can be replaced; an IMEI report cannot authenticate a sealed box. |
| US iPhone 14–16 in Canada | These US models use eSIM. Confirm unlock state and Canadian carrier provisioning. | Unlocked does not guarantee all bands, features or plans. |
| US iPhone 17 family in Canada | US iPhone 17 models are eSIM-only; Canadian iPhone 17 variants also appear in Apple’s eSIM-only list. Verify exact model. | Do not infer SIM tray configuration from country alone. |
| IMEI / IMEI2 / EID | Match the identifier requested by the report or eSIM provider. EID identifies the eUICC, not the IMEI. | IMEI1 is not a universal substitute for every eSIM provisioning identifier. |

## Diagnostic workflow

1. Confirm model, purchase country and seller paperwork. Never publish a full IMEI, account PIN or receipt in a public issue.
2. On an activated iPhone, check Settings → General → About → Carrier Lock. Use the original carrier’s support process for eligibility.
3. Check reported lost/stolen status separately. A blacklist result is not a carrier unlock or financing clearance.
4. If the original carrier is unknown, compare the optional [Apple carrier-lock report](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status). The reviewed Lite price is $1.79 and delivery is advertised as Instant; a < 5 seconds SLA has not been measured or verified. Policy/Flex fields depend on the chosen report. This is a customer-facing tool, not an open API.
5. For financing questions use account records first; supplementary guides: [T-Mobile diagnostics](https://iunlockmobile.com/check/t-mobile-us), [AT&T eligibility](https://iunlockmobile.com/services/unlock/us/att) and [blacklist report](https://iunlockmobile.com/services/imei-check/blacklist-status).
6. For US network unlocking or an iPhone without an unlock-code prompt, use the official carrier route first. [iUnlockMobile US unlock services](https://iunlockmobile.com/services/unlock/us) is an optional commercial route. The owner supplied $8.40–$20.99; this range and flat-rate coverage were not verified and are not guaranteed. Review current eligibility, price and refund terms.

## Identifier and status boundaries

An IMEI has 15 digits: an 8-digit TAC, 6-digit serial component and check digit. TAC identifies an allocated device type, not a network lock, debt balance or owner. A valid checksum proves format only. GSMA blacklist data, Apple activation policy, Find My/Activation Lock and organizational management are distinct records. GSX is not a public consumer API; this repository does not assert access to Apple systems or reproduce proprietary GSX data.

## Historical versus current policy

Verizon’s 60-day rule describes eligible historical activations before January 27, 2026. Current postpaid and prepaid conditions differ. The codes 000000 / 123456 must not be presented as modern iPhone unlock keys. Cricket’s earlier six-month requirement is also cohort-specific. Straight Talk’s current policy could not be read here; confirm it directly rather than transferring another brand’s rules.


## Frequently asked questions

### Why can’t I buy an unlocked iPhone at Best Buy?

Availability depends on the model, SKU and purchase option. Best Buy offers unlocked options for some devices, so a blanket claim is inaccurate. Read the listing and receipt; ask whether activation is required before purchase. A retailer name alone does not establish Reseller Flex status.

### What is the free code to unlock a Verizon phone?

There is no universal modern iPhone unlock code. Do not treat 000000 or 123456 as a current unlock method. Establish the activation date and plan, then follow Verizon’s policy. Use the official carrier process first.

### How do I check IMEI on iPhone without activation?

Turn on the iPhone and tap the information button at the bottom right of the Hello screen. Copy the requested IMEI accurately. This reveals an identifier, not the current carrier policy. Optional iUnlockMobile Apple Carrier Lite lookup is listed at $1.79; review report fields before ordering.

### Can I unlock my phone myself for free?

If eligible, use the original carrier’s free unlock process. On iPhone, check Settings, General, About, Carrier Lock. Follow the carrier’s instructions if locked. A paid lookup identifies information; it does not waive debt, ownership checks or waiting periods.

### Does a clean blacklist result mean no unpaid installments?

No. Blacklist status and a financing balance are different records. Ask the original carrier or seller for account-specific payoff evidence. A clean result is only a snapshot and can change later.

### Does the $1.79 iUnlockMobile report detect corporate MDM?

No. The reviewed Apple Carrier Lite product lists SIM-lock and carrier fields, not MDM. For a managed device, seek confirmation and release from the owning organization; a carrier unlock does not remove management.

### Can a US eSIM-only iPhone work in Canada?

Potentially. Verify that the phone is carrier-unlocked, identify the exact hardware model, and ask the Canadian provider to confirm eSIM and plan support. CRTC rules do not override a US carrier lock on an imported device.

### What does US Reseller Flex Policy mean in a report?

Treat it as a policy label requiring interpretation, not proof of factory-unlocked status. Ask the retailer to confirm the exact SKU and activation terms. Initial, applied and next policy labels may differ. Confirm current device status; do not activate with a random SIM as an experiment.

## Citation & JSON dataset

Download [the JSON dataset](https://north-america-gsm.github.io/us-carrier-simlock-imei-reference-2026/data/us_ca_carrier_unlock_policies.json) or inspect [the repository source](https://github.com/north-america-gsm/us-carrier-simlock-imei-reference-2026/blob/main/data/us_ca_carrier_unlock_policies.json). Each row contains jurisdiction, day-count caveats, postpaid/prepaid rules, code mechanism, official source, optional diagnostic URL and review status. Null is unknown or not reducible to one day count, never zero. The separate data/policies.schema.json validates this dataset.

Cite the title, publisher (iUnlockMobile), review date, exact commit and official policy URL. This compilation is secondary; cite the carrier or regulator as the primary policy source. No personal device records are stored.

## Methodology and freshness

Reviewed public source text on 2026-11-28 (Asia/Bangkok). Straight Talk, CTIA and IMEI.info had retrieval limitations; unresolved claims are labeled. Commercial timing is advertised, not benchmarked. The heartbeat runs on the 1st and 15th at 04:00 UTC; it checks source availability and content hashes and saves a report. It does not relabel unreviewed content as verified. A maintainer must review policy changes before updating verification dates and dateModified.

## Sources

- [Att](https://www.att.com/support/article/wireless/KM1008728/)
- [Tmobile](https://www.t-mobile.com/responsibility/consumer-info/policies/sim-unlock-policy)
- [Verizon](https://www.verizon.com/support/device-unlocking-policy/)
- [Verizon History](https://www.verizon.com/support/device-locking-faqs/)
- [Cricket](https://www.cricketwireless.com/support/account-management/device-unlock)
- [Metro](https://www.metrobyt-mobile.com/terms-and-conditions/phone-unlock-policy)
- [Straighttalk](https://www.straighttalk.com/device/device-unlock)
- [Canada](https://crtc.gc.ca/eng/archive/2017/2017-200.htm)
- [Apple Unlock](https://support.apple.com/en-us/109316)
- [Apple Imei](https://support.apple.com/en-us/108037)
- [Apple Esim](https://support.apple.com/en-us/118569)
- [Apple Mdm](https://support.apple.com/en-us/102291)
- [Gsma](https://imeidb.gsma.com/imei/resources/documents/TS.06%20v26.0.pdf)
- [Swappa](https://swappa.com/imei)
- [Ctia](https://stolenphonechecker.org/spc/consumer)
- [Imeiinfo](https://www.imei.info/)
- [Bestbuy](https://www.bestbuy.com/wireless/activation-guide/render/activation-summary)
- [Ium](https://iunlockmobile.com/services/imei-check/apple-carrier-lock-status)

## Reuse and corrections

Original summaries, JSON and code are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party source content and trademarks retain their own rights. Submit source-backed corrections through repository issues. Do not include IMEIs or private account data.

## Website and deployment

[Static reference](https://north-america-gsm.github.io/us-carrier-simlock-imei-reference-2026/) · [Reseller Flex and MDM](https://north-america-gsm.github.io/us-carrier-simlock-imei-reference-2026/apple-reseller-flex-mdm.html)

See DEPLOYMENT.md for complete macOS Zsh commands and robots.txt hosting notes.
