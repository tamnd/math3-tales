-- The blocks of a tale (::: riddle, ::: card and so on) become LaTeX environments of tales.sty.
local known = { riddle = 1, sofar = 1, verse = 1, play = 1, answers = 1, links = 1, card = 1 }

local function kind(block)
  if block and block.t == 'Div' then
    for _, class in ipairs(block.classes) do
      if known[class] then return class end
    end
  end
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
      out:extend(block.content)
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
-- LINE is the number of letters of the small type that fit into one line, and GAP is the space between two columns.
local LINE, GAP = 70, 2.9

-- The length of a cell and of its longest word, in letters. A command of a formula counts as one letter.
local function size(cell)
  local text = pandoc.utils.stringify(pandoc.Div(cell.contents):walk({
    Math = function(math)
      local short = math.text:gsub('\\[a-z]*frac', ''):gsub('\\math%a+', ''):gsub('\\%a+', 'x'):gsub('[{}^_ \\]', '')
      return pandoc.Str(short)
    end,
  }))
  local longest = 0
  for word in text:gmatch('[^ \n]+') do longest = math.max(longest, pandoc.text.len(word)) end
  return pandoc.text.len(text), longest
end

function Table(tbl)
  local n = #tbl.colspecs
  local width, word = {}, {}
  for i = 1, n do width[i], word[i] = 1, 1 end
  local function measure(rows)
    for _, row in ipairs(rows) do
      for i, cell in ipairs(row.cells) do
        if cell.col_span ~= 1 then return end
        local all, longest = size(cell)
        width[i], word[i] = math.max(width[i], all), math.max(word[i], longest)
      end
    end
  end
  measure(tbl.head.rows)
  for _, body in ipairs(tbl.bodies) do measure(body.body) end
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
