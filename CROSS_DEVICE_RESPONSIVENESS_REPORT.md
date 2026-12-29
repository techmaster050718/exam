# Cross-Device Responsiveness Report

## Files modified

- `css/performance-overview.css`
- `css/style.css`
- `css/download-result.css`
- `index.html`
- `result.html`
- `performance-overview.html`
- `js/result.js`
- `js/performance-overview.js`

## Responsive implementation

### Detailed Performance Overview

- Fluid shell width from 320 px through 4K layouts
- 10 filter controls reflow from five columns to two columns and one column
- Mobile filter panel includes a touch-friendly Show/Hide Filters control
- Wide academic tables remain contained in horizontal scroll areas
- Mobile viewport shows a horizontal-scroll indicator
- Table text and controls use touch-friendly sizes
- Page-level overflow is prevented with `overflow-x: hidden` and bounded table wrappers
- Large desktop layouts use a wider 1520 px report shell

### Result and modal surfaces

- Result action buttons become full-width on small screens
- Result statistics use two-column or one-column layouts
- Subject and attempt tables use contained scrolling
- Empty-result modal is viewport-centred, internally scrollable and escape-key accessible
- Modal actions become stacked on small screens
- Homepage result and overview controls have responsive width limits

### Download loading screen

- Loading card is bounded to the dynamic viewport height
- Long error states remain internally scrollable
- Mobile landscape uses a compact layout

### PDF

- The existing A4 portrait PDF remains text-based and vector/table based
- AutoTable performs automatic pagination and repeated table headings
- Wide analytical tables use separate sections and reasonable column widths
- Noto Sans Devanagari remains bundled for optional Hindi support
- The PDF does not use a webpage screenshot

## Browser viewport testing

Tested in Chromium using Playwright-style viewport control:

| Device class | Resolution | Page overflow |
|---|---:|---|
| Small mobile | 320 x 568 | None |
| Standard Android | 360 x 800 | None |
| iPhone | 390 x 844 | None |
| Large Android | 412 x 915 | None |
| Large iPhone | 430 x 932 | None |
| Mobile landscape | 568 x 320 | None |
| Tablet portrait | 768 x 1024 | None |
| Tablet landscape | 1024 x 768 | None |
| Large tablet | 1024 x 1366 | None |
| MacBook | 1440 x 900 | None |
| Desktop | 1920 x 1080 | None |
| Large desktop | 2560 x 1440 | None |
| 4K | 3840 x 2160 | None |

The 320 px empty-result modal was also verified to remain inside the viewport.

## Remaining limitations

- Firefox, Safari and iOS Safari automated runs are not available in the current integrated browser runner.
- PDF visual verification at 125%, 150% and 200% PDF zoom requires an actual desktop PDF reader and is not reproducible by the browser DOM tests.
- Automated mobile browser layout tests cover Chromium only.
