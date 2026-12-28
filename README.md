<p align="center">
  <img src="docs/assets/banner.svg" alt="smc-mintlify" width="100%">
</p>

<h1 align="center">smc-mintlify</h1>

How a quote becomes work on the shop floor without anyone typing it twice. This is the source of [docs.sheetmetalconnect.com](https://docs.sheetmetalconnect.com), the public guides to the Sheet Metal Connect integrations, in English and Dutch.

| Repository | Responsibility |
|---|---|
| smc-mintlify · you are here | Source of the documentation site |
| [🔧 BySoft.Integration](https://github.com/SheetMetalConnect/BySoft.Integration) | Open integration between QuotationFactory and Bystronic BySoft CAM |
| [🧱 umh-core-stack](https://github.com/SheetMetalConnect/umh-core-stack) | Starter kit that runs the Unified Namespace |

## How it works

```mermaid
flowchart TD
    QF["QuotationFactory"] -->|"QF2Odoo"| OD["Odoo"]
    QF <-->|"QF2Oseon"| OS["TRUMPF Oseon"]
    QF -->|"QF2UNS"| UNS["Unified Namespace"]
    OD <-->|"Odoo UNS Connector"| UNS
    OS -->|"Oseon2UNS"| UNS
```

## Use

| Guide | Contents |
|---|---|
| [Mintlify CLI](https://www.mintlify.com/docs/cli/install) | Install and configure |
| [QF2Odoo](qf2odoo), [QF2Oseon](qf2oseon), [QF2UNS](qf2uns), [Odoo UNS Connector](odoo-uns), [Oseon2UNS](oseon2uns), [all guides in Dutch](nl) and [changelog](CHANGELOG.md) | Components and changelogs |
| [Verification guide](.agents/skills/verify-smc-mintlify/SKILL.md) | Reproducible checks |
| [Mintlify deployments](https://www.mintlify.com/docs/deploy/deployments) | Operate and recover |

Preview the site locally with the Mintlify CLI:

```bash
npm i -g mint
mint dev
```

## Disclaimer

Shared as an open-source contribution under the [MIT licence](LICENSE), as is and without warranty of any kind. Things can change without notice. Odoo, QuotationFactory, TRUMPF, Oseon, Bystronic, BySoft and other product names are trademarks of their respective owners; naming them implies no affiliation or endorsement. Everything here is generic and contains no customer-specific information.

For customer-specific requests, contact [Sheet Metal Connect](https://sheetmetalconnect.com/contact).
