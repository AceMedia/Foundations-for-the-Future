# Point-of-Use Verification: Services Without a National ID

*Shared annex for [civil liberties](./civil-liberties.md), [democracy and reform](./democracy-and-reform.md),
[technology](../technology/science-technology-and-ai.md), [NHS and public health](../health/nhs-and-public-health.md),
[welfare](../welfare/welfare-and-wellbeing-reform.md) and [immigration](../immigration/immigration.md).
Issue #35. Drafted 11 December 2026.*

> **Summary for the reader**
> - **The stance:** no national digital ID, no central identity register, no single number that
>   links a person's dealings with the state.
> - **How services still work:** each service checks only the fact it needs (age, entitlement,
>   right to work, registration), at the moment it needs it, from the body that holds that fact.
> - **What already exists:** the national Digital ID programme has been cancelled; GOV.UK One Login and
>   the GOV.UK Wallet continue.[^gds] This annex sets the rules under which they stay a convenience
>   and never become an ID card by another name.
> - **The guarantee:** every service keeps an equal offline route, and nobody needs a smartphone,
>   an app or an account to get what they are entitled to.

---

## 1. The principle: attribute, not identity

Most transactions need one fact, not a whole identity:

| Situation | What actually needs proving | Who already knows it |
|---|---|---|
| Buying alcohol or using an adult website | Over 18 | Passport or driving licence issuer; a device's age setting |
| Claiming a benefit | Entitled to it, and is the same person each time | DWP |
| Seeing a GP | Registered patient | The practice and NHS records |
| Starting a job or renting a home | Right to work or rent | Home Office immigration records; passport issuer |
| Voting | On the register for this polling station | Electoral registration officer |
| Opening a bank account | Who you are, for anti-money-laundering | Passport or licence issuer; credit reference data |
| Paying tax | Which taxpayer record is yours | HMRC |

Point-of-use verification means the service asks the body that holds the fact, gets a yes or no (or
the minimum detail needed), and keeps nothing else.

## 2. How it works in practice

**Credentials held by the person, not a register held by the state.** The issuing body (DVLA, HM
Passport Office, DWP, an NHS trust) can give a person a digital credential stating one fact, signed so
it is very hard to forge (signing reduces forgery risk; it does not make fraud impossible). The person keeps it in a wallet app of their choice, or on paper with a code.

**Selective disclosure.** A credential can prove "over 18" without revealing the birth date, or "has
the right to work" without revealing nationality or immigration history.

**A different identifier for each service.** Where a service must recognise a returning user, it uses
an identifier that exists only for that service. The tax account and the GP surgery cannot match their
records through a shared number.

**No central log.** No body records every time a credential is used. The issuer does not learn where
it was shown.

**Certified providers, not one state app.** Private and public providers can offer wallets and checks
if certified against the UK digital identity and attributes trust framework, giving people choice and
avoiding a single point of failure.[^dvs]

## 3. Why this is not the Estonian model

Estonia delivers most public services online, and its convenience is admired.[^estonia] But it rests on
a **compulsory national ID card and a single personal code** used across every public and much private
activity, and a data-exchange layer that lets agencies link records through that code. That is exactly
what this framework rejects: it makes surveillance a design feature that depends on the goodwill of
every future government. This framework takes Estonia's service design and convenience, and leaves its
universal identifier behind.

## 4. GOV.UK One Login and the Wallet: the rules

One Login verifies a person once so they can use several government services. That is useful, and
it is also how an ID system could arrive by stealth. The rules:

1. **Never compulsory.** No service may require One Login; each keeps phone, paper and in-person routes
   of equal standing, with no longer waits.
2. **No cross-service linkage by default.** One Login may confirm a person to a service; it may not give
   services a common identifier or let departments join records through it. Any data sharing needs a
   specific legal gateway, approved by Parliament, for a stated purpose.
3. **No use for enforcement fishing.** Login and usage data may not be used for immigration, benefit or
   tax enforcement except under a warrant-like authorisation in a specific case.
4. **Statutory protection.** Put these rules in primary legislation, with a duty on the Information
   Commissioner to audit compliance and report to Parliament each year.

## 5. Hard cases

**The NHS App.** It verifies a person for health services only, against NHS records. It stays a health
service account, not an identity, and is never required to receive care (see
[NHS and public health](../health/nhs-and-public-health.md)).

**Age checks online.** The Online Safety Act requires "highly effective" age assurance on some
services, and regulations laid on 8 December 2026 would raise the social media age to 16. This
framework does not support uploading identity documents to websites. Its preferred route is an age
signal from the device or a certified credential that proves only "over 13", "over 16" or "over 18" (see
[civil liberties](./civil-liberties.md), decision C13).

**Right to work and rent.** Employers and landlords already use online Home Office checks and certified
providers. Under this annex the check returns only "yes, until [date]" and does not hand the employer or
landlord an immigration history.

**Voting.** Voter ID rules would be changed by the Representation of the People Bill, which is not yet law. Whatever document is
accepted, a free paper voter card must remain available, and no digital credential may be required.

**Fraud.** The usual argument for a national ID is fraud. Most benefit and tax fraud is about income,
circumstances and false declarations, not identity. Where identity fraud is the problem, the remedies are
stronger checks at the point of claim, data matching through specific legal gateways (for example DWP
and HMRC income data), and fraud signals shared by banks and telecoms (see
[policing](../justice/policing-and-crime.md)). None of them needs a universal identifier.

## 5a. Essentials Guarantee data

The Essentials Guarantee follows the same rules: no individual's records are sold or shared
commercially, even pseudonymised. Only aggregated, anonymous demand statistics are released, and they are
published openly rather than sold (decisions C40, C44), with small-group suppression and independent
sign-off.

## 6. Offline and inclusion guarantees

- Every service accepts in-person verification at a post office, council office or Jobcentre, and by
  phone for those who cannot travel.
- A free, paper-based credential is available to anyone who wants one, with a printed code the service
  can check.
- Trusted people (a GP, social worker, teacher, support worker) can vouch for someone without documents,
  as passport countersigning already allows.
- Disabled people, older people, people in care or prison, people experiencing homelessness and people
  without a fixed address get a named route, tested with them before launch.

## 7. Costs and risks

Most of the building blocks exist (One Login, the Wallet, the trust framework, Home Office online
checks), so the cost is mainly in law, audit and keeping offline routes properly staffed rather than new
systems. The risks are function creep (met by statute and audit), exclusion (met by equal offline
routes), and provider failure (met by certifying several providers). The comparison with a national ID
scheme is favourable: the government's own programme was cancelled, and a compulsory ID card would cost
more to build and run while creating the honeypot this design avoids.

[^gds]: GDS (2026), *Roadmap for modern digital government: quarterly report July to September 2026*. https://roadmap-for-modern-digital-government.campaign.gov.uk/about/roadmap-quarterly-report-july-september-2026/
[^dvs]: DSIT, *UK digital identity and attributes trust framework*. https://www.gov.uk/government/collections/uk-digital-identity-and-attributes-trust-framework
[^estonia]: e-Estonia, *e-Identity*. https://e-estonia.com/solutions/e-identity/id-card/
