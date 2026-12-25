# xl-slug

URL slugs for [xlang](https://github.com/hasirciogluhq/xlang): `"Çok Güzel Yazı!"` becomes `cok-guzel-yazi`. Turkish and every
other Latin alphabet, Greek and Cyrillic are written in ASCII letters.

[![ci](https://github.com/hasirciogluhq/xl-slug/actions/workflows/ci.yml/badge.svg)](https://github.com/hasirciogluhq/xl-slug/actions/workflows/ci.yml)

## Install

```bash
xl pkg add github.com/hasirciogluhq/xl-slug
xl pkg install
```

## Usage

```xlang
from "std" import println
from "github.com/hasirciogluhq/xl-slug" import slugify, uniqueSlug

@entry fn main() -> i32 {
    println("{}", &slugify("Çok Güzel Yazı!"))                      // cok-guzel-yazi
    println("{}", &slugify("Привет, мир"))                          // privet-mir
    println("{}", &uniqueSlug("yazi", |s: str| s == "yazi"))        // yazi-2
    return 0
}
```

| Function | What it does |
|---|---|
| `slugify(s)` | lower case words joined by `-` |
| `slugify(s, options)` | the same with a `SlugOptions` |
| `uniqueSlug(slug, taken)` | `slug`, or the first of `slug-2`, `slug-3`, ... for which the closure `taken` says false |
| `isSlug(s)` | whether `s` is already a slug: `a-z`, `0-9` and single `-` between words |
| `transliterate(s)` | `s` with its letters in ASCII and the rest unchanged: `Şöyle!` is `Soyle!` |

### Options

```xlang
local options = defaultOptions()
options.separator = "_"
options.maxLength = 12
options.german = true
slugify("Schöne Grüße aus Köln", options)       // schoene
```

| Field | Default | Meaning |
|---|---|---|
| `separator` | `"-"` | what stands between words |
| `lower` | `true` | lower case letters |
| `maxLength` | `0` | the longest slug in bytes, `0` for any; whole words are left out, only a first word that is too long is cut |
| `german` | `false` | `ä`, `ö`, `ü` as `ae`, `oe`, `ue` instead of `a`, `o`, `u` |

### What becomes of a character

- ASCII letters and digits stay. Other Latin, Greek and Cyrillic letters get their ASCII spelling: `ş` is `s`, `ı` is `i`, `ß` is
  `ss`, `щ` is `shch`. Letters written as a base letter and a combining mark count as the accented letter.
- An apostrophe joins: `Ankara'da` is `ankarada`.
- Everything else (spaces, punctuation, emoji, Chinese, Arabic, ...) parts two words. A text of nothing else gives an empty slug,
  so check for that before using one as a key.

## Development

```bash
xl test                          # unit tests
xl run examples/demo.xl          # the examples above
test/run.sh <xlc> <stdlib dir>   # what CI runs
python3 scripts/table.py         # writes table.xl, the spellings of the letters
```

CI runs the tests on Linux (x86-64, arm64) and Windows x86-64 with the newest `xlc` and stdlib releases.

Releases are made by [release-please](https://github.com/googleapis/release-please) from
[Conventional Commits](https://www.conventionalcommits.org/) on `main`. Merging its release pull request writes `CHANGELOG.md`, tags
the commit and creates the GitHub release.

## License

Apache 2.0
