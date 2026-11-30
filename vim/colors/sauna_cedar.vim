" Name:        Sauna Cedar
" Description: Warm light color scheme in cedar and pale wood tones, dark ink text,
"              one ember accent. Every syntax color passes WCAG AA (4.5:1).
" Author:      DIVELUX <diveluxstore@gmail.com>
" Website:     https://diveluxsaunahat.com/pages/sauna-tools
" Source:      https://github.com/divelux/sauna-cedar-themes
" Version:     1.0.0
" License:     MIT
"
" True color (gui / termguicolors) uses the exact palette; 256-color terminals
" get a tested fallback (also >= 4.5:1 on its own background).

set background=light
hi clear
if exists("syntax_on")
  syntax reset
endif
let g:colors_name = 'sauna_cedar'

hi Normal guifg=#2b1d12 guibg=#f6ead8 gui=NONE cterm=NONE ctermfg=52 ctermbg=230
hi Comment guifg=#65503b guibg=NONE gui=italic cterm=italic ctermfg=240 ctermbg=NONE
hi Constant guifg=#8a2f5c guibg=NONE gui=NONE cterm=NONE ctermfg=89 ctermbg=NONE
hi String guifg=#3a5c1d guibg=NONE gui=NONE cterm=NONE ctermfg=22 ctermbg=NONE
hi Character guifg=#3a5c1d guibg=NONE gui=NONE cterm=NONE ctermfg=22 ctermbg=NONE
hi Number guifg=#8a2f5c guibg=NONE gui=NONE cterm=NONE ctermfg=89 ctermbg=NONE
hi Boolean guifg=#8a2f5c guibg=NONE gui=bold cterm=bold ctermfg=89 ctermbg=NONE
hi Float guifg=#8a2f5c guibg=NONE gui=NONE cterm=NONE ctermfg=89 ctermbg=NONE
hi Identifier guifg=#2b1d12 guibg=NONE gui=NONE cterm=NONE ctermfg=52 ctermbg=NONE
hi Function guifg=#1d5470 guibg=NONE gui=NONE cterm=NONE ctermfg=24 ctermbg=NONE
hi Statement guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Conditional guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Repeat guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Label guifg=#9a3a10 guibg=NONE gui=NONE cterm=NONE ctermfg=88 ctermbg=NONE
hi Operator guifg=#4a3423 guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi Keyword guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Exception guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi PreProc guifg=#7a4f00 guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi Include guifg=#9a3a10 guibg=NONE gui=NONE cterm=NONE ctermfg=88 ctermbg=NONE
hi Define guifg=#9a3a10 guibg=NONE gui=NONE cterm=NONE ctermfg=88 ctermbg=NONE
hi Macro guifg=#7a4f00 guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi PreCondit guifg=#7a4f00 guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi Type guifg=#7a4a0c guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi StorageClass guifg=#9a3a10 guibg=NONE gui=NONE cterm=NONE ctermfg=88 ctermbg=NONE
hi Structure guifg=#7a4a0c guibg=NONE gui=bold cterm=bold ctermfg=58 ctermbg=NONE
hi Typedef guifg=#7a4a0c guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi Special guifg=#6a4a1c guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi SpecialChar guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Tag guifg=#9a3a10 guibg=NONE gui=NONE cterm=NONE ctermfg=88 ctermbg=NONE
hi Delimiter guifg=#4a3423 guibg=NONE gui=NONE cterm=NONE ctermfg=58 ctermbg=NONE
hi SpecialComment guifg=#5e5a2a guibg=NONE gui=italic cterm=italic ctermfg=58 ctermbg=NONE
hi Debug guifg=#a21d17 guibg=NONE gui=NONE cterm=NONE ctermfg=124 ctermbg=NONE
hi Underlined guifg=#1d5470 guibg=NONE gui=underline cterm=underline ctermfg=24 ctermbg=NONE
hi Ignore guifg=#b8936a guibg=NONE gui=NONE cterm=NONE ctermfg=180 ctermbg=NONE
hi Error guifg=#a21d17 guibg=#f6d6cf gui=bold cterm=bold ctermfg=124 ctermbg=224
hi Todo guifg=#1d5470 guibg=NONE gui=bold,italic cterm=bold,italic ctermfg=24 ctermbg=NONE
hi Title guifg=#9a3a10 guibg=NONE gui=bold cterm=bold ctermfg=88 ctermbg=NONE
hi Directory guifg=#1d5470 guibg=NONE gui=bold cterm=bold ctermfg=24 ctermbg=NONE
hi Cursor guifg=#f6ead8 guibg=#c2541a gui=NONE cterm=NONE ctermfg=230 ctermbg=166
hi lCursor guifg=#f6ead8 guibg=#c2541a gui=NONE cterm=NONE ctermfg=230 ctermbg=166
hi CursorLine guifg=NONE guibg=#efdfc6 gui=NONE cterm=NONE ctermfg=NONE ctermbg=224
hi CursorColumn guifg=NONE guibg=#efdfc6 gui=NONE cterm=NONE ctermfg=NONE ctermbg=224
hi ColorColumn guifg=NONE guibg=#efdcc0 gui=NONE cterm=NONE ctermfg=NONE ctermbg=224
hi LineNr guifg=#6e5844 guibg=#f0e2cc gui=NONE cterm=NONE ctermfg=240 ctermbg=223
hi CursorLineNr guifg=#2b1d12 guibg=#efdfc6 gui=bold cterm=bold ctermfg=52 ctermbg=224
hi SignColumn guifg=#6e5844 guibg=#f0e2cc gui=NONE cterm=NONE ctermfg=240 ctermbg=223
hi FoldColumn guifg=#6e5844 guibg=#f0e2cc gui=NONE cterm=NONE ctermfg=240 ctermbg=223
hi Folded guifg=#65503b guibg=#ecdcc4 gui=italic cterm=italic ctermfg=240 ctermbg=223
hi VertSplit guifg=#b8936a guibg=#e6cfae gui=NONE cterm=NONE ctermfg=137 ctermbg=180
hi StatusLine guifg=#2b1d12 guibg=#e6cfae gui=bold cterm=bold ctermfg=52 ctermbg=180
hi StatusLineNC guifg=#65503b guibg=#ecdcc4 gui=NONE cterm=NONE ctermfg=52 ctermbg=223
hi TabLine guifg=#65503b guibg=#e6cfae gui=NONE cterm=NONE ctermfg=52 ctermbg=180
hi TabLineFill guifg=NONE guibg=#e6cfae gui=NONE cterm=NONE ctermfg=NONE ctermbg=180
hi TabLineSel guifg=#2b1d12 guibg=#f6ead8 gui=bold cterm=bold ctermfg=52 ctermbg=230
hi Pmenu guifg=#2b1d12 guibg=#fffaf2 gui=NONE cterm=NONE ctermfg=52 ctermbg=255
hi PmenuSel guifg=#2b1d12 guibg=#f5d7bb gui=bold cterm=bold ctermfg=52 ctermbg=223
hi PmenuSbar guifg=NONE guibg=#ecdcc4 gui=NONE cterm=NONE ctermfg=NONE ctermbg=223
hi PmenuThumb guifg=NONE guibg=#b8936a gui=NONE cterm=NONE ctermfg=NONE ctermbg=137
hi Visual guifg=NONE guibg=#f5d7bb gui=NONE cterm=NONE ctermfg=NONE ctermbg=223
hi VisualNOS guifg=NONE guibg=#f5d7bb gui=underline cterm=underline ctermfg=NONE ctermbg=223
hi Search guifg=#2b1d12 guibg=#f2d58c gui=NONE cterm=NONE ctermfg=52 ctermbg=222
hi IncSearch guifg=#2b1d12 guibg=#f0b07a gui=NONE cterm=NONE ctermfg=52 ctermbg=215
hi CurSearch guifg=#2b1d12 guibg=#f0b07a gui=bold cterm=bold ctermfg=52 ctermbg=215
hi MatchParen guifg=#2b1d12 guibg=#efd2a8 gui=bold cterm=bold ctermfg=52 ctermbg=223
hi NonText guifg=#b8936a guibg=NONE gui=NONE cterm=NONE ctermfg=180 ctermbg=NONE
hi EndOfBuffer guifg=#c9a982 guibg=NONE gui=NONE cterm=NONE ctermfg=180 ctermbg=NONE
hi SpecialKey guifg=#b8936a guibg=NONE gui=NONE cterm=NONE ctermfg=180 ctermbg=NONE
hi Whitespace guifg=#cdb491 guibg=NONE gui=NONE cterm=NONE ctermfg=180 ctermbg=NONE
hi Conceal guifg=#65503b guibg=NONE gui=NONE cterm=NONE ctermfg=240 ctermbg=NONE
hi ErrorMsg guifg=#a21d17 guibg=NONE gui=bold cterm=bold ctermfg=124 ctermbg=NONE
hi WarningMsg guifg=#7a4f00 guibg=NONE gui=bold cterm=bold ctermfg=58 ctermbg=NONE
hi MoreMsg guifg=#3a5c1d guibg=NONE gui=bold cterm=bold ctermfg=22 ctermbg=NONE
hi ModeMsg guifg=#2b1d12 guibg=NONE gui=bold cterm=bold ctermfg=52 ctermbg=NONE
hi Question guifg=#3a5c1d guibg=NONE gui=bold cterm=bold ctermfg=22 ctermbg=NONE
hi WildMenu guifg=#2b1d12 guibg=#f5d7bb gui=bold cterm=bold ctermfg=52 ctermbg=223
hi QuickFixLine guifg=NONE guibg=#f5d7bb gui=bold cterm=bold ctermfg=NONE ctermbg=223
hi DiffAdd guifg=NONE guibg=#dfe8cb gui=NONE cterm=NONE ctermfg=NONE ctermbg=194
hi DiffChange guifg=NONE guibg=#dce6ee gui=NONE cterm=NONE ctermfg=NONE ctermbg=255
hi DiffDelete guifg=#a21d17 guibg=#ead8cc gui=NONE cterm=NONE ctermfg=124 ctermbg=224
hi DiffText guifg=NONE guibg=#c5d6e4 gui=bold cterm=bold ctermfg=NONE ctermbg=153
hi SpellBad guifg=NONE guibg=NONE gui=undercurl cterm=underline ctermfg=NONE ctermbg=NONE guisp=#a21d17
hi SpellCap guifg=NONE guibg=NONE gui=undercurl cterm=underline ctermfg=NONE ctermbg=NONE guisp=#1d5470
hi SpellRare guifg=NONE guibg=NONE gui=undercurl cterm=underline ctermfg=NONE ctermbg=NONE guisp=#8a2f5c
hi SpellLocal guifg=NONE guibg=NONE gui=undercurl cterm=underline ctermfg=NONE ctermbg=NONE guisp=#3a5c1d
hi ToolbarLine guifg=NONE guibg=#e6cfae gui=NONE cterm=NONE ctermfg=NONE ctermbg=180
hi ToolbarButton guifg=#2b1d12 guibg=#ecdcc4 gui=bold cterm=bold ctermfg=52 ctermbg=223

" Neovim / LSP diagnostics and Tree-sitter fallbacks
hi link WinSeparator VertSplit
hi link NormalFloat Pmenu
hi link FloatBorder VertSplit
if has('nvim')
hi link @variable Identifier
hi link @property Special
hi link @parameter Special
hi link @variable.parameter Special
hi link @function.builtin Function
hi link @constructor Type
hi link @punctuation Delimiter
hi link @tag.attribute Special
hi link @text.title Title
hi link @markup.heading Title
hi link @text.uri Underlined
hi link @markup.link.url Underlined
endif
hi DiagnosticError guifg=#a21d17 ctermfg=124
hi DiagnosticWarn guifg=#7a4f00 ctermfg=58
hi DiagnosticInfo guifg=#1d5470 ctermfg=24
hi DiagnosticHint guifg=#65503b ctermfg=240
hi DiagnosticUnderlineError gui=undercurl cterm=underline guisp=#a21d17
hi DiagnosticUnderlineWarn gui=undercurl cterm=underline guisp=#c98a1c
hi DiagnosticUnderlineInfo gui=undercurl cterm=underline guisp=#1d5470
hi DiagnosticUnderlineHint gui=undercurl cterm=underline guisp=#65503b

" Terminal (:terminal) colors, all readable on the light background
let s:ansi = ['#2b1d12', '#a21d17', '#3a5c1d', '#7a4f00', '#1d5470', '#8a2f5c', '#1f5f5b', '#65503b',
      \ '#4a3423', '#8a1712', '#2f4c17', '#6b4500', '#16455c', '#73264c', '#184e4b', '#4a3423']
if has('nvim')
  for s:i in range(16)
    let g:terminal_color_{s:i} = s:ansi[s:i]
  endfor
elseif exists('*term_setansicolors')
  let g:terminal_ansi_colors = s:ansi
endif
unlet s:ansi

" vim: set sw=2 ts=2 et:
