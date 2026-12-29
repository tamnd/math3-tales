-- The blocks of a tale (::: riddle, ::: card and so on) become LaTeX environments of tales.sty.
local known = { riddle = 1, sofar = 1, verse = 1, play = 1, answers = 1, links = 1, card = 1 }

function Div(div)
  for _, class in ipairs(div.classes) do
    if known[class] then
      local out = pandoc.List({ pandoc.RawBlock('latex', '\\begin{tale' .. class .. '}') })
      out:extend(div.content)
      out:insert(pandoc.RawBlock('latex', '\\end{tale' .. class .. '}'))
      return out
    end
  end
end
