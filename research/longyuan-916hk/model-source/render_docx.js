// Render report_blocks.json to DOCX with docx-js.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, HeadingLevel, PageBreak, Header, Footer, PageNumber, BorderStyle, ExternalHyperlink,
  LevelFormat, TableLayoutType,
} = require("docx");

const [, , blocksPath, chartDir, outPath] = process.argv;
const blocks = JSON.parse(fs.readFileSync(blocksPath, "utf8"));
const FONT = "Times New Roman";
const NAVY = "1F3864";
const PAGE_W = 11906, PAGE_H = 16838; // A4 in DXA
const MARGIN = 1080; // 0.75 inch
const CONTENT_W = PAGE_W - 2 * MARGIN; // 9746 DXA

function runs(text, opts = {}) {
  return [new TextRun({ text, font: FONT, size: opts.size || 21, bold: opts.bold, italics: opts.italics, color: opts.color })];
}
function para(text, opts = {}) {
  return new Paragraph({
    children: runs(text, opts),
    spacing: { before: opts.before ?? 0, after: opts.after ?? 120, line: opts.line ?? 276 },
    alignment: opts.align || AlignmentType.LEFT,
    keepNext: opts.keepNext,
    border: opts.border,
  });
}
function cellPara(text, align, opts) {
  const t = String(text ?? "");
  let child;
  if (/^https?:\/\//.test(t)) {
    child = new ExternalHyperlink({ link: t, children: [new TextRun({ text: t, font: FONT, size: opts.size, color: "1F4E9A", underline: {} })] });
  } else {
    child = new TextRun({ text: t, font: FONT, size: opts.size, bold: opts.bold, color: opts.color });
  }
  return new Paragraph({ children: [child], alignment: align === "r" ? AlignmentType.RIGHT : AlignmentType.LEFT, spacing: { before: 20, after: 20 } });
}
function table(b) {
  const total = b.widths.reduce((a, c) => a + c, 0);
  const colW = b.widths.map((w) => Math.floor((w / total) * CONTENT_W));
  const tableW = colW.reduce((a, c) => a + c, 0);
  const size = Math.round((b.font || 8) * 2);
  const border = { style: BorderStyle.SINGLE, size: 2, color: "BFBFBF" };
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const mk = (cells, isHead, isBold, rowIdx) => new TableRow({
    tableHeader: isHead,
    cantSplit: true,
    children: cells.map((c, j) => new TableCell({
      width: { size: colW[j], type: WidthType.DXA },
      shading: isHead ? { type: ShadingType.CLEAR, fill: NAVY, color: "auto" } : (rowIdx % 2 === 1 ? { type: ShadingType.CLEAR, fill: "F3F5FA", color: "auto" } : undefined),
      margins: { top: 30, bottom: 30, left: 70, right: 70 },
      borders: { top: none, left: none, right: none, bottom: border },
      children: [cellPara(c, isHead ? (j === 0 ? "l" : (b.align[j] || "r")) : (b.align[j] || "r"), { size, bold: isHead || isBold, color: isHead ? "FFFFFF" : undefined })],
    })),
  });
  const rows = [mk(b.head, true, false, -1)];
  b.rows.forEach((r, i) => rows.push(mk(r, false, b.bold_rows.includes(i), i)));
  const out = [];
  out.push(para(b.title, { bold: true, size: 20, color: NAVY, before: 160, after: 60, keepNext: true }));
  out.push(new Table({ width: { size: tableW, type: WidthType.DXA }, columnWidths: colW, layout: TableLayoutType.FIXED, rows }));
  out.push(para("Source: " + b.source, { size: 15, italics: true, color: "595959", before: 40, after: 160 }));
  return out;
}
function chart(b) {
  const file = path.join(chartDir, b.file);
  const data = fs.readFileSync(file);
  // read PNG size
  const w = data.readUInt32BE(16), h = data.readUInt32BE(20);
  const dispW = 620; // px at 96dpi ~ 6.46in
  const dispH = Math.round((h / w) * dispW);
  return [
    para(b.caption, { bold: true, size: 19, color: NAVY, before: 140, after: 40, keepNext: true }),
    new Paragraph({ children: [new ImageRun({ type: "png", data, transformation: { width: dispW, height: dispH }, altText: { title: b.caption, description: b.caption, name: b.file } })], alignment: AlignmentType.CENTER, spacing: { after: 140 } }),
  ];
}

const children = [];
for (const b of blocks) {
  if (b.t === "title") {
    children.push(para(b.date, { size: 18, color: "595959", after: 80 }));
    children.push(new Paragraph({ children: runs(b.text, { size: 36, bold: true, color: NAVY }), spacing: { after: 80 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: NAVY, space: 4 } } }));
    children.push(para(b.sub, { size: 24, italics: true, color: "262626", after: 200, line: 300 }));
  } else if (b.t === "h1") {
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: b.text })] }));
  } else if (b.t === "h2") {
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: b.text })] }));
  } else if (b.t === "p") {
    if (b.style === "lead") children.push(para(b.text, { size: 22, bold: false, after: 140 }));
    else if (b.style === "note") children.push(new Paragraph({ children: runs(b.text, { size: 18, italics: true, color: "404040" }), spacing: { before: 60, after: 160 }, shading: { type: ShadingType.CLEAR, fill: "F2F2F2", color: "auto" }, border: { left: { style: BorderStyle.SINGLE, size: 18, color: NAVY, space: 6 } } }));
    else children.push(para(b.text, { justify: true }));
  } else if (b.t === "bullets") {
    for (const it of b.items) children.push(new Paragraph({ numbering: { reference: "bullets", level: 0 }, children: runs(it), spacing: { after: 80, line: 276 } }));
  } else if (b.t === "table") {
    children.push(...table(b));
  } else if (b.t === "chart") {
    children.push(...chart(b));
  } else if (b.t === "pb") {
    children.push(new Paragraph({ children: [new PageBreak()] }));
  }
}

const doc = new Document({
  creator: "Claude",
  title: "China Longyuan Power (916 HK): initiation of coverage",
  description: "Equity research initiation report",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 30, bold: true, color: NAVY }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 23, bold: true, color: "2F5496" }, paragraph: { spacing: { before: 180, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    headers: { default: new Header({ children: [new Paragraph({ children: [new TextRun({ text: "China Longyuan Power (916 HK)  |  Initiating coverage  |  26 November 2026", font: FONT, size: 16, color: "7F7F7F" })], alignment: AlignmentType.RIGHT })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ font: FONT, size: 16, color: "7F7F7F", children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES] }), new TextRun({ text: "   |   Prepared by Claude (AI) for the reader's review; not investment advice.", font: FONT, size: 16, color: "7F7F7F" })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(outPath, buf); console.log("wrote", outPath, buf.length); });
