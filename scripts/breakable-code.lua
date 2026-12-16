-- Pandoc filter for the PDF build: let inline code break anywhere, so long Lean names and paths
-- in table cells wrap instead of overrunning the next column.
local function escape(s)
  return (s:gsub("[\\{}_#%%&%$%^~]", function(c)
    if c == "\\" then return "\\textbackslash{}" end
    if c == "^" then return "\\textasciicircum{}" end
    if c == "~" then return "\\textasciitilde{}" end
    return "\\" .. c
  end))
end

function Code(el)
  if FORMAT:match("latex") then
    local parts = {}
    for _, code in utf8.codes(el.text) do
      parts[#parts + 1] = escape(utf8.char(code))
    end
    return pandoc.RawInline("latex", "\\texttt{" .. table.concat(parts, "\\allowbreak{}") .. "}")
  end
end

-- Link text such as "src/New/Data/DataExist.lean:41" is a single word to LaTeX; add break
-- points after path separators so it also wraps inside a table cell.
function Link(el)
  if FORMAT:match("latex") then
    el.content = el.content:walk({
      Str = function(s)
        if not s.text:match("[/.:]") then return nil end
        local out = escape(s.text):gsub("([/.:])", "%1\\allowbreak{}")
        return pandoc.RawInline("latex", out)
      end,
    })
    return el
  end
end
