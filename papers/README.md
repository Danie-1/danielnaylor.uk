# papers/

Journal metadata for arXiv papers. Each file is named by arXiv identifier
(without version suffix, e.g. `2607.14316.yaml`). If no file exists for a
paper, nothing is shown beside the title on the papers page.

## Format

```yaml
status: published       # required: "published", "to appear", or "submitted"
journal: "Journal Name Volume (Year), Pages"   # recommended
url: "https://doi.org/..."                     # optional link to journal version
```

## Examples

### Published paper

```yaml
status: published
journal: "Random Structures and Algorithms 61 (2022), 520–542"
url: "https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.21072"
```

Renders as: _Random Structures and Algorithms 61 (2022), 520–542._
with `[journal]` link next to `[html] [pdf]`.

### Accepted, not yet published

```yaml
status: to appear
journal: "International Mathematics Research Notices"
```

Renders as: _International Mathematics Research Notices_, to appear.

### Submitted (no journal link yet)

```yaml
status: submitted
```

Renders as: _Submitted._

### No file

If no `<arxiv-id>.yaml` exists, no journal info is shown at all.
