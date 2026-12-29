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
