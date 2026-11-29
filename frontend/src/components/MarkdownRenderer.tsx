import React from 'react';

interface MarkdownRendererProps {
  content: string;
}

export const MarkdownRenderer: React.FC<MarkdownRendererProps> = ({ content }) => {
  // Simple, robust markdown processor for tables, headers, lists, quotes, and inline code
  const renderFormattedText = (text: string) => {
    // Process bold, italic, inline code
    const parts = text.split(/(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*)/g);
    return parts.map((part, index) => {
      if (part.startsWith('`') && part.endsWith('`')) {
        return (
          <code key={index} className="px-1.5 py-0.5 rounded bg-white/10 text-accent font-mono text-xs">
            {part.slice(1, -1)}
          </code>
        );
      }
      if (part.startsWith('**') && part.endsWith('**')) {
        return (
          <strong key={index} className="font-semibold text-white">
            {part.slice(2, -2)}
          </strong>
        );
      }
      if (part.startsWith('*') && part.endsWith('*')) {
        return (
          <em key={index} className="italic text-text-secondary">
            {part.slice(1, -1)}
          </em>
        );
      }
      return part;
    });
  };

  const lines = content.split('\n');
  const renderedElements: React.ReactNode[] = [];
  let inTable = false;
  let tableHeader: string[] = [];
  let tableRows: string[][] = [];

  const flushTable = () => {
    if (inTable && tableHeader.length > 0) {
      renderedElements.push(
        <div key={`table-${renderedElements.length}`} className="my-3 overflow-x-auto rounded-lg border border-surface-border">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="bg-surface-elevated/70 border-b border-surface-border text-primary font-medium">
                {tableHeader.map((th, i) => (
                  <th key={i} className="p-2.5">
                    {renderFormattedText(th.trim())}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {tableRows.map((row, rIndex) => (
                <tr key={rIndex} className="border-b border-surface-border/50 hover:bg-white/[0.02]">
                  {row.map((cell, cIndex) => (
                    <td key={cIndex} className="p-2.5 text-text-primary">
                      {renderFormattedText(cell.trim())}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
    }
    inTable = false;
    tableHeader = [];
    tableRows = [];
  };

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    // Table detection
    if (line.trim().startsWith('|') && line.trim().endsWith('|')) {
      const cells = line
        .trim()
        .slice(1, -1)
        .split('|')
        .map((c) => c.trim());

      // If separator line like | :--- | :--- |
      if (cells.every((c) => /^:?-+:?$/.test(c.replace(/\s+/g, '')))) {
        continue;
      }

      if (!inTable) {
        inTable = true;
        tableHeader = cells;
      } else {
        tableRows.push(cells);
      }
      continue;
    } else if (inTable) {
      flushTable();
    }

    // Headers
    if (line.startsWith('### ')) {
      renderedElements.push(
        <h3 key={i} className="text-base font-semibold text-primary-light mt-3 mb-1.5 flex items-center gap-1.5">
          {renderFormattedText(line.replace('### ', ''))}
        </h3>
      );
      continue;
    }
    if (line.startsWith('#### ')) {
      renderedElements.push(
        <h4 key={i} className="text-sm font-semibold text-white/90 mt-2.5 mb-1">
          {renderFormattedText(line.replace('#### ', ''))}
        </h4>
      );
      continue;
    }

    // Blockquotes
    if (line.startsWith('> ')) {
      renderedElements.push(
        <blockquote key={i} className="border-l-2 border-primary/70 bg-primary/5 px-3 py-1.5 my-2 rounded-r text-xs text-text-secondary italic">
          {renderFormattedText(line.replace('> ', ''))}
        </blockquote>
      );
      continue;
    }

    // Unordered Lists
    if (line.trim().startsWith('- ') || line.trim().startsWith('* ')) {
      renderedElements.push(
        <div key={i} className="flex items-start gap-2 my-1 text-xs text-text-primary pl-2">
          <span className="text-primary mt-1 text-[8px]">•</span>
          <span className="flex-1">{renderFormattedText(line.trim().slice(2))}</span>
        </div>
      );
      continue;
    }

    // Numbered lists
    const numMatch = line.trim().match(/^(\d+)\.\s+(.*)/);
    if (numMatch) {
      renderedElements.push(
        <div key={i} className="flex items-start gap-2 my-1 text-xs text-text-primary pl-2">
          <span className="text-secondary font-mono text-[11px] font-medium">{numMatch[1]}.</span>
          <span className="flex-1">{renderFormattedText(numMatch[2])}</span>
        </div>
      );
      continue;
    }

    // Plain text / paragraph
    if (line.trim()) {
      renderedElements.push(
        <p key={i} className="text-xs leading-relaxed text-text-primary/95 my-1.5">
          {renderFormattedText(line)}
        </p>
      );
    }
  }

  if (inTable) {
    flushTable();
  }

  return <div className="space-y-0.5">{renderedElements}</div>;
};
