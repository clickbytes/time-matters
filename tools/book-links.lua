-- Keep local page references and their fragments usable after compilation.
function Link(link)
  local target = link.target
  -- The preserved Polish source spells this old bookmark with an en dash.
  if target == "#hrcm-01–02-sześć-iteracji-modelu" then
    link.target = "#hrcm-0102-sześć-iteracji-modelu"
    return link
  end
  if target:match("^%a[%w+.-]*:") or target:match("^//") then return link end
  local path, suffix = target:match("^([^?#]*)(.*)$")
  link.target = path:gsub("%.[Mm][Dd]$", ".html") .. suffix
  return link
end

-- Historical sources use plain TeX font switches inside braced labels.
function Math(math)
  math.text = math.text:gsub("{\\rm%s+([^{}]+)}", "{\\mathrm{%1}}")
                       :gsub("{\\bf%s*(%d+)}", "{\\mathbf{%1}}")
  return math
end
