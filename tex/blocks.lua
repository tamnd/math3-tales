-- The blocks of a tale (::: riddle, ::: card and so on) become LaTeX environments of tales.sty.
local known = { riddle = 1, sofar = 1, verse = 1, play = 1, answers = 1, links = 1, card = 1, part = 1, source = 1 }

local function tex(text) return pandoc.RawBlock('latex', text) end

local function kind(block)
  if block and block.t == 'Div' then
    for _, class in ipairs(block.classes) do
      if known[class] then return class end
    end
  end
end

-- A paragraph that is only one bold text is the title of a verse.
local function verse(content)
  local first = content[1]
  if first and first.t == 'Para' and #first.content == 1 and first.content[1].t == 'Strong' then
    local title = pandoc.List({ pandoc.RawInline('latex', '\\taleversetitle{') })
    title:extend(first.content[1].content)
    title:insert(pandoc.RawInline('latex', '}'))
    content[1] = pandoc.Plain(title)
  end
  return content
end

-- The fixed parts at the end of a tale: the secret stands on a tint, and the history notes have space between them.
local function part(div)
  local out = pandoc.List({})
  if div.classes:includes('secret') then
    out:insert(tex('\\taleend'))
    for _, block in ipairs(div.content) do
      if block.t == 'BlockQuote' then
        out:insert(tex('\\begin{talesecret}'))
        out:extend(block.content)
        out:insert(tex('\\end{talesecret}'))
      else
        out:insert(block)
      end
    end
  elseif div.classes:includes('history') then
    out:insert(div.content[1])
    out:insert(tex('\\begin{talehistory}'))
    for i = 2, #div.content do out:insert(div.content[i]) end
    out:insert(tex('\\end{talehistory}'))
  else
    out:extend(div.content)
  end
  return out
end

-- The first column of Alice's notebook is bold. This runs before all the rest.
local function notebook(div)
  if not div.classes:includes('notebook') then return nil end
  return div:walk({ Table = function(tbl)
    for _, body in ipairs(tbl.bodies) do
      for _, row in ipairs(body.body) do
        row.cells[1].contents = row.cells[1].contents:walk({ Plain = function(plain)
          return pandoc.Plain({ pandoc.Strong(plain.content) })
        end })
      end
    end
    return tbl
  end })
end

-- "Chapter 3. Title" and "3.1 Title": the number becomes a part of its own, so that tales.sty can put it above the title.
function Header(head)
  local text = pandoc.utils.stringify(head)
  local words = head.level == 1 and text:match('^%S+ %d+%. ') and 3 or head.level == 2 and text:match('^%d+%.%d+ ') and 1
  if not words then return nil end
  local number, rest = '', pandoc.List({})
  for i, inline in ipairs(head.content) do
    if i <= words then number = number .. (inline.t == 'Str' and inline.text or ' ') elseif i > words + 1 then rest:insert(inline) end
  end
  -- the full stop is not printed above the title
  local name, stop = number:match('^(.-)(%.?)$')
  rest:insert(1, pandoc.RawInline('latex', '\\talenumber{' .. name .. '}{' .. stop .. '}'))
  head.content = rest
  return head
end

function Blocks(blocks)
  local out = pandoc.List({})
  for i, block in ipairs(blocks) do
    local class = kind(block)
    if class then
      -- the heading of the cards stays on the page of the first card
      if class == 'card' and kind(blocks[i - 1]) ~= 'card' then
        out:insert(pandoc.RawBlock('latex', '\\par\\nopagebreak'))
      end
      out:insert(pandoc.RawBlock('latex', '\\begin{tale' .. class .. '}'))
      out:extend(class == 'part' and part(block) or class == 'verse' and verse(block.content) or block.content)
      out:insert(pandoc.RawBlock('latex', '\\end{tale' .. class .. '}'))
    else
      -- a page can end between a heading and a table, so the heading asks for room for itself and the first rows
      local after = blocks[i + 1]
      if block.t == 'Header' and after and after.t == 'Table' then
        out:insert(pandoc.RawBlock('latex', '\\needspace{9\\baselineskip}'))
      end
      out:insert(block)
    end
  end
  return out
end

-- Program text, for example Lean: always black, in one piece. A coloured block needs macros that book.tex does not have.
function CodeBlock(block)
  return pandoc.RawBlock('latex', '\\begin{talecode}\n\\begin{verbatim}\n' .. block.text .. '\n\\end{verbatim}\n\\end{talecode}')
end

function Code(code)
  return pandoc.Code(code.text)
end

-- A table that is too wide for the page gets columns with a width, so that the text in it breaks into lines. All other
-- tables get their natural width, also those with a long line in the source, to which pandoc gives equal columns.
-- LINE is the number of letters of the small type that fit into one line, GAP is the space between two columns, and
-- BOLD is the width of a letter in the head row, which has bold type.
local LINE, GAP, BOLD = 68, 2.7, 1.13

-- The length of a cell and of its longest word, in letters. A command of a formula counts as one letter, and a sign
-- with space around it, such as "=" or "+", counts as two.
local function size(cell)
  local text = pandoc.utils.stringify(pandoc.Div(cell.contents):walk({
    Math = function(math)
      local short = math.text:gsub('\\[a-z]*frac', ''):gsub('\\math%a+', ''):gsub('\\%a+', 'x'):gsub('[{}^_ \\]', '')
      short = short:gsub('.[=+<>-]', '%0x')
      return pandoc.Str(short)
    end,
  }))
  local longest = 0
  for word in text:gmatch('[^ \n]+') do longest = math.max(longest, pandoc.text.len(word)) end
  return pandoc.text.len(text), longest
end

local function widths(tbl)
  local n = #tbl.colspecs
  local width, word = {}, {}
  for i = 1, n do width[i], word[i] = 1, 1 end
  local function measure(rows, letter)
    for _, row in ipairs(rows) do
      for i, cell in ipairs(row.cells) do
        if cell.col_span ~= 1 then return end
        local all, longest = size(cell)
        width[i], word[i] = math.max(width[i], all * letter), math.max(word[i], longest * letter)
      end
    end
  end
  measure(tbl.head.rows, BOLD)
  for _, body in ipairs(tbl.bodies) do measure(body.body, 1) end
  local room, total = LINE - GAP * (n - 1), 0
  for i = 1, n do total = total + width[i] end
  if total <= room then
    for i, spec in ipairs(tbl.colspecs) do tbl.colspecs[i] = { spec[1], nil } end
    return tbl
  end
  -- a column never gets less than its longest word; the rest is shared by what each column still needs
  local least, need = 0, 0
  for i = 1, n do
    word[i] = math.min(word[i] + 1, width[i] + 1)
    least = least + word[i]
    need = need + math.max(width[i] + 1 - word[i], 0)
  end
  local free = math.max(room - least, 0)
  local sum = math.max(room, least)
  for i, spec in ipairs(tbl.colspecs) do
    local w = word[i] + (need > 0 and free * math.max(width[i] + 1 - word[i], 0) / need or 0)
    tbl.colspecs[i] = { spec[1], w / sum }
  end
  return tbl
end

-- LaTeX cannot find the end of \\textbf in a cell when a matrix in it has an "&". Braces around the bold text hide the "&".
local function bold(strong)
  local matrix = false
  strong:walk({ Math = function(math) matrix = matrix or math.text:find('&', 1, true) ~= nil end })
  if not matrix then return nil end
  local out = pandoc.List({ pandoc.RawInline('latex', '{\\bfseries ') })
  out:extend(strong.content)
  out:insert(pandoc.RawInline('latex', '}'))
  return out
end

-- The rules of tales.sty go into the table: a tint behind the heads and a thin line between two rows.
function Table(tbl)
  tbl = widths(tbl)
  for _, row in ipairs(tbl.head.rows) do
    for _, cell in ipairs(row.cells) do
      cell.contents = cell.contents:walk({ Plain = function(plain)
        return #plain.content > 0 and pandoc.Plain({ pandoc.Strong(plain.content) }) or nil
      end })
    end
  end
  tbl = tbl:walk({ Strong = bold })
  local text = pandoc.write(pandoc.Pandoc({ tbl }), 'latex', { wrap_text = 'none' })
  text = text:gsub('{@{}', '{@{\\hspace{6pt}}', 1):gsub('@{}}', '@{\\hspace{6pt}}}', 1)
  text = text:gsub('\\linewidth %- (%d+)\\tabcolsep', function(n) return '\\linewidth - 12pt - ' .. n .. '\\tabcolsep' end)
  text = text:gsub('(\\begin{minipage}%[b%]{\\linewidth}\\%a+\n)', '%1\\strut '):gsub('\n\\end{minipage}', '\\strut%0')
  text = text:gsub('\\toprule\\noalign{}', '\\taletop'):gsub('\\midrule\\noalign{}', '\\talemid')
  text = text:gsub('\\bottomrule\\noalign{}', '\\talebottom')
  local from = select(2, text:find('\\endlastfoot\n', 1, true)) or select(2, text:find('\\endhead\n', 1, true))
  local to = text:find('\\end{longtable}', 1, true)
  local rows = text:sub(from + 1, to - 1):gsub('\\\\\n', '\\\\\n\\talehair\n')
  rows = rows:gsub('\\talehair\n$', '')
  return tex(text:sub(1, from) .. rows .. text:sub(to))
end

return { { Div = notebook }, { Header = Header, Table = Table, CodeBlock = CodeBlock, Code = Code, Blocks = Blocks } }
