# Chapter 27 figures and rendering

The [source manifest](img/MANIFEST.md) records provenance, rights, dimensions and caption qualifications for the 16 historical images. Each appears once, linked to its full-size file. A calculated figure adds a seventeenth image. Two pairs of source images share captions. The resulting 15 figures are numbered in reading order.

| Figure | Section | What the reader can check |
|---|---|---|
| 27.1 | 27.1 | The undated portrait of Gibbs and the 1873 list of state and process quantities. The portrait imprint gives no date. |
| 27.2 | 27.1 | Gibbs’s 1873 entropy–temperature diagrams. The work rectangle and the heat input have different areas. |
| 27.3 | 27.1 | The section through the energy surface on p. 402 and the note on entropy and available energy. |
| 27.4 | 27.2 | Mathematical reconstruction of (27.66), showing the contacts and the energy gap at their midpoint. |
| 27.5 | 27.2 | The 1873 projection of the three contacts. Gibbs supplies his volume and entropy directions on [p. 330](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=356) and relates the projection to that convention on p. 394. |
| 27.6 | 27.3 | Maxwell’s clay model and the missing carbon dioxide data. The editorial date falls on the preceding page. The later extract concerns a different letter. |
| 27.7 | 27.3 | The 1875 legend and Fig. 26d. Maxwell drew energy increasing downwards. |
| 27.8 | 27.3 | Bumstead’s report of the cast in 1906. It supplies no precise dispatch or receipt date. |
| 27.9 | 27.4 | The Clausius epigraph on the first page of the paper. The extremum conditions follow on the next page. |
| 27.10 | 27.4 | The transition from fixed to variable masses in (11)–(12) on p. 116. |
| 27.11 | 27.5 | Massieu’s first characteristic function in the October 1869 paper. |
| 27.12 | 27.6 | Gibbs’s definition and phase count on p. 152. |
| 27.13 | 27.7 | The equal-volume mixing calculation and logarithm of two on p. 227. |
| 27.14 | 27.8 | Pressure work is separate in (697) and included through ζ in (699) on p. 520. |
| 27.15 | 27.8 | The Clark comparison and Helmholtz’s concentrated and dilute preparations on p. 26. |

## Construction of Fig. 27.4

The [plotting program](../code/ch27/figures.py) calculates the figure directly from the polynomial in §27.2. In scaled coordinates, subtract the supporting plane $20s-10v+7$ from the homogeneous energy to obtain

$$\Delta u=(s-2-v/2)^2+(v-1)^2(v-3)^2.$$

The upper panel shows contours over $0.5\le v\le3.5$ and $2\le s\le4$. The two squares vanish together only at $(s,v)=(2.5,1)$ and $(3.5,3)$. The lower panel follows $s=2+v/2$, the dashed line through those contacts. Volume increases to the right in both panels. The ordinate changes from entropy to the upward energy difference. The tangent plane on this line has height 47. At $(3,2)$ the homogeneous energy is 48 and the equal mixture has energy 47. The program verifies these values and both zeroes. This construction illustrates the chapter’s mathematical example. It uses no measured data or physical cast.

## Source link repair

The publisher returned HTTP 404 for the former issue URL ending in `FullIssues/Vol27-2.pdf`. The [current journal PDF](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=36) matched the saved source byte for byte, 478,721 bytes, SHA-256 `69665c6e3b0cb763668894737e78cc61238cb8b8ee8150c90491e94104a6e5b2`. The correspondence notes retain all seven page links to PDF pages 37, 39, 44, 45 and 46. The repair changed only the filename.

## Checks on the reading copy

Figure insertion was tested for idempotence. The chapter check passed with eight episodes, 61 numbered equations, 60 notes and eight worked solutions. The link check verified 208 anchors, 261 links and 17 full-size image destinations. The manuscript and captions yielded 79 distinct source destinations including page fragments. All 26 underlying remote documents responded to the online probe.

The reading copy rendered through a local server on port 8827. The 1400, 768 and 390 pixel viewports all rendered 61 of 61 displays, with no MathJax errors, broken images or page overflow. The desktop view needed no local equation scrolling. One tablet display and 56 phone displays had wider equations contained in local scrolling regions. The desktop figure and the phone-size Maxwell page pair were inspected directly. No changes to proof text or the inherited stylesheet were needed.
