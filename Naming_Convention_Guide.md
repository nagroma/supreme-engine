# Document Naming Convention Guide

This project uses a structured naming convention so documents can be sorted, grouped, and analyzed consistently — especially when processed by Claude or other AI tools.

Every processed document must follow this pattern:

<DocType>_<YYYYMMDD>_<Source>_<OriginalFileName>.txt

---

## 1. DocType (Controlled Vocabulary)

Choose one of the following categories:

- **Atty** — attorney letters  
- **Email** — emails converted to text  
- **Minutes** — meeting minutes  
- **GovDoc** — bylaws, covenants, articles, amendments  
- **Memo** — internal notes, summaries, analyses  
- **Response** — rebuttals, clarifications  

---

## 2. Date (YYYYMMDD)

Use the date associated with the document.  
If no date is embedded, extract it from the filename.

---

## 3. Source (Author or Association)

The **Source** identifies who created or owns the document.

### A. If the document has an individual author → use their last name

Examples:  
Lancey, Hanner, BobIrons, Morgan, Vaughn

### B. If the document belongs to an association → use the abbreviation

| Abbrev | Association Name(s) |
|--------|----------------------|
| **CH** | The Clubhouse; The Clubhouse at Highland Park |
| **HP** | Highland Park POA; HPPOA |
| **G**  | The Grove at Highland Park |
| **F**  | The Farm at Highland Park |
| **LW** | Lakewood / Lakewood Capital |

### C. If neither applies → use the entity name as-is

---

## 4. Original Filename

Use the original filename **without the extension** as the final segment.  
This preserves traceability back to the source file.

Example:

Input file:  
20200225 Letter from Bob's attorney.jpeg

Original filename segment:  
20200225 Letter from Bob's attorney

---

## 5. Final Filename Example

Atty_20260220_Lancey_20260220 Letter from Bob's attorney.txt

This ensures:

- chronological sorting  
- grouping by author or association  
- preservation of original context  
- Claude‑friendly ingestion
