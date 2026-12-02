# Directory data

`organizations.json` is the editable source for the generated `DIRECTORY.md`.
It is a small repository dataset, with no database, credentials or network
service required to read it. Schema version: **1**.

| Field | Meaning |
|---|---|
| `schema_version` | Integer format version; currently `1` |
| `reviewed_on` | Date of the latest directory review, ISO `YYYY-MM-DD`; individual source dates remain authoritative |
| `scope` | Directory inclusion scope |
| `categories` | Stable category keys mapped to display labels |
| `tags` | Stable focus tags mapped to their intended meanings |
| `organizations` | Array of entries described below |

| Entry field | Meaning |
|---|---|
| `id` | Unique lowercase identifier; preserve it when a name or affiliation changes |
| `name` | Display name of the lab, group, center, program or company |
| `category` | One key from `categories`; it describes the entry's role in this list |
| `parent` | University or parent institution when applicable; `null` for standalone company entries, without asserting legal independence |
| `homepage` | Official public entry point; some institutional programs use their parent homepage |
| `focus` | Brief paraphrase of the cited official research or product scope |
| `mission_relevance` | Our interpretation of why to follow it for RSI/general robot intelligence; not an organization's endorsement or a verified capability |
| `tags` | Nonempty array of discovery tags defined at the top level |
| `sources` | Nonempty array of primary-source records |

| Source field | Meaning |
|---|---|
| `url` | Official page, documentation or institutional report supporting this entry |
| `title` | Short source label or page title |
| `reviewed_on` | Date the source overview or selected excerpt was screened; not the publication date |
| `inspection` | `official-overview`: retrieved overview text screened; `official-excerpt`: only selected official excerpts or browser-accessible passages screened |
| `note` | Optional limitations, historical context or access problems |

Neither inspection label means full-paper reading, source-code inspection or
independent experimental verification. Access errors and JavaScript-only pages
are not treated as successful content checks. Official excerpts can still support
a narrow inclusion when their limits are recorded.

Keep per-entry descriptions supported by their linked sources. Add dedicated
paper, code, dataset or license metadata only after inspecting those artifacts;
the current schema intentionally makes no blanket open-source claim. Do not
store downloaded pages, contact lists or personal information in this dataset.
